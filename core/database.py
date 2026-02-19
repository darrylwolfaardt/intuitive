"""
SurrealDB client wrapper for the Intuitive Brain.

Compatible with surrealdb Python SDK v1.0.8.
Handles all graph operations: creating nodes, edges, querying
for context, and running introspection queries.
"""

from __future__ import annotations

import json
import os
from typing import Optional

from surrealdb import AsyncWsSurrealConnection

from core.models import (
    AgentArchetype,
    AgentContext,
    Fragment,
    ProposedContradiction,
    ProposedEntity,
    ProposedPainPoint,
    ProposedProcessStep,
    ProposedQuestion,
    ProposedRelationship,
    ProposedTemporalLayer,
    SynthesiserOutput,
)


def _to_dict(val) -> dict | list | None:
    """
    Normalise SurrealDB return values to plain dicts/lists.

    The v1.0.8 SDK can return RecordID objects, custom types, etc.
    This helper ensures we always work with plain Python types.
    """
    if val is None:
        return None
    if isinstance(val, dict):
        return {k: _to_dict(v) for k, v in val.items()}
    if isinstance(val, list):
        return [_to_dict(item) for item in val]
    # RecordID and other SurrealDB types have __str__
    if hasattr(val, '__str__') and not isinstance(val, (str, int, float, bool)):
        return str(val)
    return val


def _extract_results(raw) -> list[dict]:
    """
    Extract a list of records from a query result.

    Handles the various shapes that query() can return in v1.0.8:
    - A list of dicts (normal SELECT)
    - A single dict (single record)
    - None or empty
    - Wrapped in [{"result": [...], "status": "OK"}] (query_raw style)
    """
    if raw is None:
        return []
    normalised = _to_dict(raw)
    if isinstance(normalised, list):
        # Check if it's the old-style wrapped format
        if (
            normalised
            and isinstance(normalised[0], dict)
            and "result" in normalised[0]
            and "status" in normalised[0]
        ):
            inner = normalised[0].get("result")
            return inner if isinstance(inner, list) else ([inner] if inner else [])
        return normalised
    if isinstance(normalised, dict):
        return [normalised]
    return []


def _extract_id(record) -> str:
    """Get string ID from a record, handling RecordID objects."""
    if isinstance(record, dict):
        rid = record.get("id", "")
        return str(rid)
    if isinstance(record, list) and record:
        return _extract_id(record[0])
    return str(record)


class BrainDB:
    """Client for the Intuitive Brain's SurrealDB instance."""

    def __init__(
        self,
        url: str = None,
        namespace: str = "brain",
        database: str = "discovery",
        username: str = None,
        password: str = None,
    ):
        self.url = url or os.getenv("SURREAL_URL", "ws://localhost:8080")
        self.namespace = namespace
        self.database = database
        self.username = username or os.getenv("SURREAL_USER", "root")
        self.password = password or os.getenv("SURREAL_PASS", "root")
        self.db: Optional[AsyncWsSurrealConnection] = None

    async def connect(self):
        """Connect and authenticate."""
        self.db = AsyncWsSurrealConnection(self.url)
        await self.db.connect()
        await self.db.signin({"username": self.username, "password": self.password})
        await self.db.use(self.namespace, self.database)

    async def close(self):
        """Close connection."""
        if self.db:
            await self.db.close()



    async def initialize_schema(self, schema_path: str = "schema.surql"):
        """Execute schema statements one at a time (SDK v1.0.8 requirement)."""
        with open(schema_path) as f:
            raw = f.read()

        # Strip comment-only lines
        lines = [
            line for line in raw.splitlines()
            if not line.strip().startswith("--")
        ]
        cleaned = "\n".join(lines)

        statements = [s.strip() for s in cleaned.split(";")]
        ok = 0
        failed = 0
        for stmt in statements:
            if not stmt:
                continue
            try:
                await self.db.query(stmt)
                ok += 1
            except Exception as e:
                print(f"  ⚠  Schema warning: {e}\n     Statement: {stmt[:80]}...")
                failed += 1

        print(f"  Schema: {ok} statements OK, {failed} warnings.")


    # ========================================================================
    # QUERY HELPERS
    # ========================================================================

    async def _query(self, sql: str, vars: dict = None) -> list[dict]:
        """Run a query and return normalised list of records."""
        raw = await self.db.query(sql, vars)
        return _extract_results(raw)

    async def _query_first(self, sql: str, vars: dict = None) -> Optional[dict]:
        """Run a query and return the first record or None."""
        results = await self._query(sql, vars)
        return results[0] if results else None

    # ========================================================================
    # FRAGMENT OPERATIONS
    # ========================================================================

    async def ingest_fragment(self, fragment: Fragment) -> str:
        """Store a fragment and return its ID."""
        data = fragment.model_dump(exclude_none=True, mode="json")
        result = await self.db.create("fragment", data)
        return _extract_id(result)

    async def ingest_fragments(self, fragments: list[Fragment]) -> list[str]:
        """Batch ingest fragments."""
        ids = []
        for f in fragments:
            fid = await self.ingest_fragment(f)
            ids.append(fid)
        return ids

    async def get_fragments(
        self,
        source_type: Optional[str] = None,
        limit: int = 50,
        offset: int = 0,
    ) -> list[dict]:
        """Retrieve fragments, optionally filtered by source type."""
        if source_type:
            return await self._query(
                "SELECT * FROM fragment WHERE source_type = $source_type "
                "ORDER BY ingested_at ASC LIMIT $limit START $offset",
                {"source_type": source_type, "limit": limit, "offset": offset},
            )
        return await self._query(
            "SELECT * FROM fragment ORDER BY ingested_at ASC LIMIT $limit START $offset",
            {"limit": limit, "offset": offset},
        )

    async def search_fragments(self, query: str, limit: int = 10) -> list[dict]:
        """Search fragments by keyword using string contains."""
        return await self._query(
            "SELECT * FROM fragment "
            "WHERE string::contains(string::lowercase(content), string::lowercase($query)) "
            "LIMIT $limit",
            {"query": query, "limit": limit},
        )

    # ========================================================================
    # ENTITY OPERATIONS
    # ========================================================================

    async def create_entity(
        self,
        entity: ProposedEntity,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create an entity node and link it to evidence fragments."""
        data = {
            "name": entity.name,
            "kind": entity.kind.value,
            "description": entity.description,
            "confidence": entity.confidence,
            "status": "proposed",
            "discovered_by": agent.value,
            "generation": generation,
            "aliases": entity.aliases,
            "properties": entity.properties,
        }
        result = await self.db.create("entity", data)
        entity_id = _extract_id(result)

        # Link to evidence fragments
        for frag_id in entity.evidence_fragment_ids:
            await self._create_evidence_link(entity_id, frag_id, agent, generation)

        return entity_id

    async def find_entity_by_name(self, name: str) -> Optional[dict]:
        """Find an entity by name or alias."""
        return await self._query_first(
            "SELECT * FROM entity WHERE name = $name "
            "OR $name IN aliases LIMIT 1",
            {"name": name},
        )

    async def get_entities(
        self,
        status: Optional[str] = None,
        min_confidence: float = 0.0,
        limit: int = 100,
    ) -> list[dict]:
        """Get entities with optional filters."""
        query = "SELECT * FROM entity WHERE confidence >= $min_conf"
        params: dict = {"min_conf": min_confidence, "limit": limit}
        if status:
            query += " AND status = $status"
            params["status"] = status
        query += " ORDER BY confidence DESC LIMIT $limit"
        return await self._query(query, params)

    async def update_entity_confidence(
        self, entity_id: str, new_confidence: float
    ):
        """Update an entity's confidence score."""
        await self.db.query(
            "UPDATE type::record($table, $id) SET confidence = $conf, updated_at = time::now()",
            {"table": "entity", "id": entity_id.split(":")[-1], "conf": new_confidence},
        )

    # ========================================================================
    # RELATIONSHIP OPERATIONS
    # ========================================================================

    async def create_relationship(
        self,
        rel: ProposedRelationship,
        agent: AgentArchetype,
        generation: int,
    ) -> Optional[str]:
        """Create a graph edge between two entities."""
        from_entity = await self.find_entity_by_name(rel.from_entity)
        to_entity = await self.find_entity_by_name(rel.to_entity)

        if not from_entity or not to_entity:
            return None

        edge_table = rel.relationship_type.value
        from_id = from_entity["id"]
        to_id = to_entity["id"]

        result = await self._query(
            f"RELATE $from_id->{edge_table}->$to_id SET "
            f"confidence = $conf, discovered_by = $agent, "
            f"generation = $gen, notes = $notes, "
            f"created_at = time::now()",
            {
                "from_id": from_id,
                "to_id": to_id,
                "conf": rel.confidence,
                "agent": agent.value,
                "gen": generation,
                "notes": rel.notes,
            },
        )
        return _extract_id(result[0]) if result else None

    # ========================================================================
    # PROCESS STEP OPERATIONS
    # ========================================================================

    async def create_process_step(
        self,
        step: ProposedProcessStep,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create a process step node."""
        data = {
            "process_name": step.process_name,
            "step_number": step.step_number,
            "description": step.description,
            "step_type": step.step_type.value,
            "condition": step.condition,
            "confidence": step.confidence,
            "discovered_by": agent.value,
            "generation": generation,
        }
        result = await self.db.create("process_step", data)
        step_id = _extract_id(result)

        # Link to actor entity if specified
        if step.actor:
            actor = await self.find_entity_by_name(step.actor)
            if actor:
                await self.db.query(
                    "UPDATE type::record($table, $id) SET actor = $actor",
                    {"table": "process_step", "id": step_id.split(":")[-1], "actor": actor["id"]},
                )

        for frag_id in step.evidence_fragment_ids:
            await self._create_evidence_link(step_id, frag_id, agent, generation)

        return step_id

    # ========================================================================
    # QUESTION OPERATIONS
    # ========================================================================

    async def create_question(
        self,
        question: ProposedQuestion,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create a question node and link to related entities."""
        data = {
            "text": question.text,
            "category": question.category.value,
            "priority": question.priority.value,
            "status": "open",
            "raised_by": agent.value,
            "generation": generation,
        }
        result = await self.db.create("question", data)
        q_id = _extract_id(result)

        for entity_name in question.related_entities:
            entity = await self.find_entity_by_name(entity_name)
            if entity:
                await self._query(
                    "RELATE $entity_id->relates_to->$question_id SET "
                    "relationship_type = 'has_question', "
                    "discovered_by = $agent, generation = $gen",
                    {
                        "entity_id": entity["id"],
                        "question_id": q_id,
                        "agent": agent.value,
                        "gen": generation,
                    },
                )
        return q_id

    # ========================================================================
    # CONTRADICTION OPERATIONS
    # ========================================================================

    async def create_contradiction(
        self,
        contradiction: ProposedContradiction,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create a contradiction node."""
        data = {
            "description": contradiction.description,
            "truth_version_a": contradiction.truth_version_a.value,
            "truth_version_b": contradiction.truth_version_b.value,
            "severity": contradiction.severity.value,
            "status": "open",
            "raised_by": agent.value,
            "generation": generation,
        }
        result = await self.db.create("contradiction", data)
        c_id = _extract_id(result)

        for frag_id in contradiction.evidence_fragment_ids:
            await self._create_evidence_link(c_id, frag_id, agent, generation)
        for entity_name in contradiction.related_entities:
            entity = await self.find_entity_by_name(entity_name)
            if entity:
                await self._query(
                    "RELATE $entity_id->relates_to->$contradiction_id SET "
                    "relationship_type = 'has_contradiction', "
                    "discovered_by = $agent, generation = $gen",
                    {
                        "entity_id": entity["id"],
                        "contradiction_id": c_id,
                        "agent": agent.value,
                        "gen": generation,
                    },
                )
        return c_id

    # ========================================================================
    # PAIN POINT OPERATIONS
    # ========================================================================

    async def create_pain_point(
        self,
        pain: ProposedPainPoint,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create a pain point node."""
        data = {
            "description": pain.description,
            "pain_type": pain.pain_type.value,
            "severity": pain.severity.value,
            "quote": pain.quote,
            "emotional_signal": pain.emotional_signal,
            "discovered_by": agent.value,
            "generation": generation,
        }
        result = await self.db.create("pain_point", data)
        p_id = _extract_id(result)

        for frag_id in pain.evidence_fragment_ids:
            await self._create_evidence_link(p_id, frag_id, agent, generation)
        for entity_name in pain.related_entities:
            entity = await self.find_entity_by_name(entity_name)
            if entity:
                await self._query(
                    "RELATE $entity_id->relates_to->$pain_id SET "
                    "relationship_type = 'has_pain_point', "
                    "discovered_by = $agent, generation = $gen",
                    {
                        "entity_id": entity["id"],
                        "pain_id": p_id,
                        "agent": agent.value,
                        "gen": generation,
                    },
                )
        return p_id

    # ========================================================================
    # TEMPORAL LAYER OPERATIONS
    # ========================================================================

    async def create_temporal_layer(
        self,
        layer: ProposedTemporalLayer,
        agent: AgentArchetype,
        generation: int,
    ) -> str:
        """Create a temporal layer node."""
        data = {
            "name": layer.name,
            "estimated_period": layer.estimated_period,
            "description": layer.description,
            "indicators": layer.indicators,
            "discovered_by": agent.value,
            "generation": generation,
        }
        result = await self.db.create("temporal_layer", data)
        t_id = _extract_id(result)

        for frag_id in layer.evidence_fragment_ids:
            await self._create_evidence_link(t_id, frag_id, agent, generation)
        for entity_name in layer.related_entities:
            entity = await self.find_entity_by_name(entity_name)
            if entity:
                await self._query(
                    "RELATE $entity_id->relates_to->$layer_id SET "
                    "relationship_type = 'belongs_to_era', "
                    "discovered_by = $agent, generation = $gen",
                    {
                        "entity_id": entity["id"],
                        "layer_id": t_id,
                        "agent": agent.value,
                        "gen": generation,
                    },
                )
        return t_id

    # ========================================================================
    # WORLD MODEL / REFLECTION OPERATIONS
    # ========================================================================

    async def save_world_model(self, output: SynthesiserOutput) -> str:
        """Save a new version of the world model."""
        current = await self._query_first(
            "SELECT version FROM world_model ORDER BY version DESC LIMIT 1"
        )
        next_version = (current["version"] + 1) if current else 1

        data = {
            "version": next_version,
            "narrative": output.narrative,
            "system_type": output.system_type,
            "subsystem_count": len(output.subsystems),
            "overall_confidence": output.overall_confidence,
            "maturity": output.maturity.value,
            "subsystems": output.subsystems,
            "key_insights": output.key_insights,
            "key_concerns": output.key_concerns,
            "recommendations": output.recommendations,
        }
        result = await self.db.create("world_model", data)
        return _extract_id(result)

    async def get_current_world_model(self) -> Optional[dict]:
        """Get the latest world model."""
        return await self._query_first(
            "SELECT * FROM world_model ORDER BY version DESC LIMIT 1"
        )

    async def save_reflection(
        self,
        agent: AgentArchetype,
        generation: int,
        summary: str,
        insights: list[str] = None,
        concerns: list[str] = None,
        recommendations: list[str] = None,
    ) -> str:
        """Save an agent's reflection."""
        stats = await self.get_graph_stats()
        data = {
            "agent": agent.value,
            "generation": generation,
            "summary": summary,
            "confidence_distribution": stats.get("confidence_distribution"),
            "open_questions_count": stats.get("open_questions"),
            "contradictions_count": stats.get("open_contradictions"),
            "key_insights": insights or [],
            "key_concerns": concerns or [],
            "recommendations": recommendations or [],
        }
        result = await self.db.create("reflection", data)
        return _extract_id(result)

    # ========================================================================
    # INTROSPECTION QUERIES
    # ========================================================================

    async def get_graph_stats(self) -> dict:
        """Get summary statistics of the current graph state."""
        stats = {}

        # Count queries - handle various return formats
        count_queries = {
            "fragments": "SELECT count() AS c FROM fragment GROUP ALL",
            "entities": "SELECT count() AS c FROM entity GROUP ALL",
            "questions_open": "SELECT count() AS c FROM question WHERE status = 'open' GROUP ALL",
            "contradictions_open": "SELECT count() AS c FROM contradiction WHERE status = 'open' GROUP ALL",
            "pain_points": "SELECT count() AS c FROM pain_point GROUP ALL",
            "process_steps": "SELECT count() AS c FROM process_step GROUP ALL",
            "temporal_layers": "SELECT count() AS c FROM temporal_layer GROUP ALL",
            "reflections": "SELECT count() AS c FROM reflection GROUP ALL",
        }

        for name, query in count_queries.items():
            try:
                row = await self._query_first(query)
                stats[name] = row.get("c", row.get("count", 0)) if row else 0
            except Exception:
                stats[name] = 0

        # Confidence distribution
        try:
            row = await self._query_first(
                "SELECT "
                "  math::mean(confidence) AS mean_confidence, "
                "  math::min(confidence) AS min_confidence, "
                "  math::max(confidence) AS max_confidence "
                "FROM entity GROUP ALL"
            )
            stats["confidence_distribution"] = row if row else None
        except Exception:
            stats["confidence_distribution"] = None

        return stats

    async def get_low_confidence_entities(self, threshold: float = 0.3) -> list[dict]:
        """Get entities below a confidence threshold."""
        return await self._query(
            "SELECT * FROM entity WHERE confidence < $threshold "
            "AND status = 'proposed' ORDER BY confidence ASC",
            {"threshold": threshold},
        )

    async def get_orphan_fragments(self) -> list[dict]:
        """Find fragments not linked to any discovered knowledge."""
        return await self._query(
            "SELECT * FROM fragment WHERE "
            "count(<-evidenced_by) = 0"
        )

    async def get_open_questions(self, priority: Optional[str] = None) -> list[dict]:
        """Get open questions, optionally filtered by priority."""
        query = "SELECT * FROM question WHERE status = 'open'"
        params = {}
        if priority:
            query += " AND priority = $priority"
            params["priority"] = priority
        query += " ORDER BY priority ASC, created_at ASC"
        return await self._query(query, params)

    async def get_questions_numbered(self, priority: Optional[str] = None, include_resolved: bool = False) -> list[dict]:
        """Get questions with a display index for interactive selection."""
        query = "SELECT * FROM question"
        params = {}
        conditions = []
        if not include_resolved:
            conditions.append("status = 'open'")
        if priority:
            conditions.append("priority = $priority")
            params["priority"] = priority
        if conditions:
            query += " WHERE " + " AND ".join(conditions)
        query += " ORDER BY priority ASC, created_at ASC"
        questions = await self._query(query, params)
        for i, q in enumerate(questions):
            q["_index"] = i + 1
        return questions

    async def resolve_question(
        self,
        question_id: str,
        answer: str,
        resolved_by: str = "manual",
    ) -> bool:
        """Mark a question as answered."""
        try:
            await self._query(
                "UPDATE $qid SET "
                "status = 'answered', "
                "answer = $answer, "
                "resolved_by = $resolved_by, "
                "resolved_at = time::now()",
                {
                    "qid": question_id,
                    "answer": answer,
                    "resolved_by": resolved_by,
                },
            )
            return True
        except Exception:
            return False

    async def dismiss_question(
        self,
        question_id: str,
        reason: str = "",
    ) -> bool:
        """Mark a question as won't answer."""
        try:
            await self._query(
                "UPDATE $qid SET "
                "status = 'wont_answer', "
                "answer = $reason, "
                "resolved_at = time::now()",
                {
                    "qid": question_id,
                    "answer": reason,
                },
            )
            return True
        except Exception:
            return False

    async def reopen_question(self, question_id: str) -> bool:
        """Reopen a previously resolved question."""
        try:
            await self._query(
                "UPDATE $qid SET "
                "status = 'open', "
                "answer = NONE, "
                "resolved_at = NONE, "
                "resolved_by = NONE",
                {"qid": question_id},
            )
            return True
        except Exception:
            return False

    async def get_entity_neighborhood(self, entity_name: str, depth: int = 2) -> dict:
        """Get an entity and its surrounding graph neighborhood."""
        entity = await self.find_entity_by_name(entity_name)
        if not entity:
            return {"entity": None, "relationships": [], "questions": [], "pain_points": []}

        eid = entity["id"]

        outgoing = await self._query_first(
            "SELECT ->calls->entity AS calls, "
            "->reads_from->entity AS reads, "
            "->writes_to->entity AS writes, "
            "->depends_on->entity AS depends, "
            "->triggers->entity AS triggers, "
            "->contains->entity AS contains, "
            "->seems_related->entity AS related "
            "FROM ONLY $eid",
            {"eid": eid},
        )

        incoming = await self._query_first(
            "SELECT <-calls<-entity AS called_by, "
            "<-reads_from<-entity AS read_by, "
            "<-writes_to<-entity AS written_by, "
            "<-depends_on<-entity AS depended_on_by, "
            "<-triggers<-entity AS triggered_by, "
            "<-contains<-entity AS contained_by "
            "FROM ONLY $eid",
            {"eid": eid},
        )

        questions = await self._query_first(
            "SELECT ->relates_to->question AS questions FROM ONLY $eid",
            {"eid": eid},
        )
        pain_points = await self._query_first(
            "SELECT ->relates_to->pain_point AS pain_points FROM ONLY $eid",
            {"eid": eid},
        )

        return {
            "entity": entity,
            "outgoing": outgoing or {},
            "incoming": incoming or {},
            "questions": questions or {},
            "pain_points": pain_points or {},
        }

    # ========================================================================
    # CONTEXT BUILDING (for agent prompts)
    # ========================================================================

    async def build_agent_context(
        self,
        fragments: list[Fragment],
        focus_area: Optional[str] = None,
    ) -> AgentContext:
        """Build the context object that gets passed to agents."""
        world = await self.get_current_world_model()

        entities = await self.get_entities(limit=200)
        entity_summaries = [
            {
                "id": str(e.get("id", "")),
                "name": e.get("name", ""),
                "kind": e.get("kind", ""),
                "confidence": e.get("confidence", 0),
                "status": e.get("status", ""),
                "description": e.get("description", ""),
            }
            for e in entities
        ]

        questions = await self.get_open_questions()
        question_summaries = [
            {
                "id": str(q.get("id", "")),
                "text": q.get("text", ""),
                "category": q.get("category", ""),
                "priority": q.get("priority", ""),
            }
            for q in questions
        ]

        # Determine generation
        max_gen = 0
        try:
            row = await self._query_first(
                "SELECT math::max(generation) AS max_gen FROM entity GROUP ALL"
            )
            if row:
                val = row.get("max_gen", 0)
                # math::max on empty table returns infinity
                if val is not None and isinstance(val, (int, float)) and val != float("inf"):
                    max_gen = int(val)
        except Exception:
            pass
        
        return AgentContext(
            world_model=world.get("narrative") if world else None,
            generation=int(max_gen) + 1,
            fragments=fragments,
            existing_entities=entity_summaries,
            existing_questions=question_summaries,
            focus_area=focus_area,
        )

    # ========================================================================
    # INTERNAL HELPERS
    # ========================================================================

    async def _create_evidence_link(
        self, node_id: str, fragment_id: str, agent: AgentArchetype, generation: int
    ):
        """Create an evidenced_by edge from a node to a fragment."""
        # Ensure fragment_id is a proper record reference
        if not str(fragment_id).startswith("fragment:"):
            fragment_id = f"fragment:{fragment_id}"
        try:
            await self._query(
                "RELATE $node_id->evidenced_by->$fragment_id SET "
                "discovered_by = $agent, generation = $gen, created_at = time::now()",
                {
                    "node_id": node_id,
                    "fragment_id": fragment_id,
                    "agent": agent.value,
                    "gen": generation,
                },
            )
        except Exception as e:
            # Evidence linking is best-effort — don't fail the whole operation
            pass
