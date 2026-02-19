"""
Orchestrator for the Intuitive Brain.

Manages the sequence of agent passes, persists their outputs
to SurrealDB, and coordinates the reflection/synthesis cycle.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Optional

from core.database import BrainDB
from core.models import (
    AgentArchetype,
    AgentContext,
    ArchaeologistOutput,
    CataloguerOutput,
    EmpathOutput,
    Fragment,
    ScepticOutput,
    StorytellerOutput,
    SynthesiserOutput,
)
from agents.archetypes import (
    AGENT_REGISTRY,
    AgentDependencies,
    _build_user_message,
)

logger = logging.getLogger("intuitive-brain")


class BrainOrchestrator:
    """
    Orchestrates the multi-pass discovery process.

    Usage:
        db = BrainDB()
        await db.connect()
        orchestrator = BrainOrchestrator(db)

        # Ingest raw materials
        await orchestrator.ingest_documents("path/to/docs/")

        # Run a discovery pass
        await orchestrator.run_discovery_pass()

        # Or run individual agents
        await orchestrator.run_agent(AgentArchetype.CATALOGUER)

        # Synthesise current understanding
        await orchestrator.synthesise()

        # Get a status report
        report = await orchestrator.status_report()
    """

    def __init__(self, db: BrainDB, model: str = "anthropic:claude-sonnet-4-20250514"):
        self.db = db
        self.model = model
        self.current_generation = 0

    async def initialize(self):
        """Initialize the database schema."""
        await self.db.initialize_schema()
        logger.info("Brain schema initialized.")

    # ========================================================================
    # INGESTION
    # ========================================================================

    async def ingest_fragments(self, fragments: list[Fragment]) -> list[str]:
        """Ingest a batch of fragments into the brain."""
        ids = await self.db.ingest_fragments(fragments)
        logger.info(f"Ingested {len(ids)} fragments.")
        return ids

    # ========================================================================
    # AGENT EXECUTION
    # ========================================================================

    async def run_agent(
        self,
        archetype: AgentArchetype,
        fragments: Optional[list[Fragment]] = None,
        focus_area: Optional[str] = None,
        batch_size: int = 20,
    ) -> dict:
        """
        Run a single agent archetype across all fragments.

        If fragments are explicitly provided, runs a single pass on those
        fragments (used by run_discovery_pass and direct callers).

        If no fragments are provided, paginates through the entire fragment
        store in batches of batch_size, accumulating results. This ensures
        all ingested material is seen regardless of corpus size.

        The Synthesiser is a special case: it works from the graph state,
        not fragments, so it always runs as a single pass.
        """
        # Explicit fragments supplied — single pass, preserve existing behaviour
        if fragments is not None:
            return await self._run_single_batch(archetype, fragments, focus_area)

        # Synthesiser reads from the graph, not fragments — single pass only
        if archetype == AgentArchetype.SYNTHESISER:
            return await self._run_single_batch(archetype, [], focus_area)

        # Paginate through all fragments
        combined_stats: dict = {
            "entities": 0,
            "relationships": 0,
            "questions": 0,
            "process_steps": 0,
            "contradictions": 0,
            "pain_points": 0,
            "temporal_layers": 0,
            "batches": 0,
        }
        last_output = None
        offset = 0

        while True:
            raw = await self.db.get_fragments(limit=batch_size, offset=offset)
            if not raw:
                break

            batch = [
                Fragment(
                    id=str(r.get("id", "")),
                    source_type=r["source_type"],
                    source_ref=r["source_ref"],
                    content=r["content"],
                    chunk_index=r.get("chunk_index"),
                    tags=r.get("tags", []),
                )
                for r in raw
            ]

            result = await self._run_single_batch(archetype, batch, focus_area)

            if result.get("status") == "no_fragments":
                break

            for key, val in result.get("stats", {}).items():
                combined_stats[key] = combined_stats.get(key, 0) + val
            combined_stats["batches"] += 1
            last_output = result.get("output")

            logger.info(
                f"{archetype.value}: batch {combined_stats['batches']} complete "
                f"(offset {offset}–{offset + len(batch)})"
            )

            # If the batch was smaller than requested we've reached the end
            if len(raw) < batch_size:
                break

            offset += batch_size

        logger.info(
            f"{archetype.value}: all batches complete — "
            f"{combined_stats['batches']} batches, stats: {combined_stats}"
        )

        return {
            "agent": archetype.value,
            "stats": combined_stats,
            "output": last_output,
        }

    async def _run_single_batch(
        self,
        archetype: AgentArchetype,
        fragments: list[Fragment],
        focus_area: Optional[str] = None,
    ) -> dict:
        """
        Run one agent pass on a specific list of fragments.

        This is the primitive that run_agent's pagination loop calls.
        Also used directly when callers supply explicit fragments.
        """
        agent = AGENT_REGISTRY[archetype]

        if not fragments and archetype != AgentArchetype.SYNTHESISER:
            logger.warning(f"No fragments to process for {archetype.value}")
            return {"agent": archetype.value, "status": "no_fragments"}

        # Build context
        context = await self.db.build_agent_context(fragments, focus_area)
        self.current_generation = context.generation

        user_message = _build_user_message(context)
        deps = AgentDependencies(db=self.db, context=context)

        logger.info(
            f"Running {archetype.value} (generation {context.generation}) "
            f"on {len(fragments)} fragments..."
        )

        result = await agent.run(user_message, deps=deps)
        output = result.output  # PydanticAI current: result.output not result.data

        stats = await self._persist_output(archetype, output, context.generation)

        logger.info(f"{archetype.value} batch complete: {stats}")

        return {
            "agent": archetype.value,
            "generation": context.generation,
            "stats": stats,
            "output": output,
        }

    async def _persist_output(
        self,
        archetype: AgentArchetype,
        output,
        generation: int,
    ) -> dict:
        """Persist an agent's output to SurrealDB."""
        stats = {
            "entities": 0,
            "relationships": 0,
            "questions": 0,
            "process_steps": 0,
            "contradictions": 0,
            "pain_points": 0,
            "temporal_layers": 0,
        }

        # --- Cataloguer ---
        if isinstance(output, CataloguerOutput):
            for entity in output.entities:
                await self.db.create_entity(entity, archetype, generation)
                stats["entities"] += 1
            for rel in output.relationships:
                await self.db.create_relationship(rel, archetype, generation)
                stats["relationships"] += 1
            for q in output.questions:
                await self.db.create_question(q, archetype, generation)
                stats["questions"] += 1

        # --- Storyteller ---
        elif isinstance(output, StorytellerOutput):
            for step in output.processes:
                await self.db.create_process_step(step, archetype, generation)
                stats["process_steps"] += 1
            for rel in output.relationships:
                await self.db.create_relationship(rel, archetype, generation)
                stats["relationships"] += 1
            for q in output.questions:
                await self.db.create_question(q, archetype, generation)
                stats["questions"] += 1

        # --- Sceptic ---
        elif isinstance(output, ScepticOutput):
            for c in output.contradictions:
                await self.db.create_contradiction(c, archetype, generation)
                stats["contradictions"] += 1
            for q in output.questions:
                await self.db.create_question(q, archetype, generation)
                stats["questions"] += 1
            # Resolve open questions where evidence supports it
            for resolution in output.resolved_questions:
                if resolution.confidence >= 0.7:
                    # Find the matching open question
                    open_qs = await self.db.get_open_questions()
                    match = next(
                        (q for q in open_qs if q.get("text") == resolution.question_text),
                        None,
                    )
                    if match:
                        await self.db.resolve_question(
                            match["id"],
                            resolution.answer,
                            resolved_by=f"sceptic (confidence: {resolution.confidence:.2f})",
                        )
                        stats["resolved_questions"] = stats.get("resolved_questions", 0) + 1
                        logger.info(
                            f"Auto-resolved question: {resolution.question_text[:80]}..."
                        )
                    else:
                        logger.warning(
                            f"Sceptic proposed resolution for unmatched question: "
                            f"{resolution.question_text[:80]}..."
                        )
                else:
                    # Low confidence â€” create a note but don't auto-resolve
                    logger.info(
                        f"Sceptic proposed low-confidence resolution "
                        f"({resolution.confidence:.2f}) for: {resolution.question_text[:80]}..."
                    )
            # Adjust confidence scores
            for name in output.challenged_entities:
                entity = await self.db.find_entity_by_name(name)
                if entity:
                    new_conf = max(0.1, entity.get("confidence", 0.5) - 0.15)
                    await self.db.update_entity_confidence(entity["id"], new_conf)
            for name in output.reinforced_entities:
                entity = await self.db.find_entity_by_name(name)
                if entity:
                    new_conf = min(0.95, entity.get("confidence", 0.5) + 0.1)
                    await self.db.update_entity_confidence(entity["id"], new_conf)

        # --- Archaeologist ---
        elif isinstance(output, ArchaeologistOutput):
            for layer in output.temporal_layers:
                await self.db.create_temporal_layer(layer, archetype, generation)
                stats["temporal_layers"] += 1
            for rel in output.relationships:
                await self.db.create_relationship(rel, archetype, generation)
                stats["relationships"] += 1
            for q in output.questions:
                await self.db.create_question(q, archetype, generation)
                stats["questions"] += 1

        # --- Empath ---
        elif isinstance(output, EmpathOutput):
            for pain in output.pain_points:
                await self.db.create_pain_point(pain, archetype, generation)
                stats["pain_points"] += 1
            for q in output.questions:
                await self.db.create_question(q, archetype, generation)
                stats["questions"] += 1

        # --- Synthesiser ---
        elif isinstance(output, SynthesiserOutput):
            await self.db.save_world_model(output)
            await self.db.save_reflection(
                agent=archetype,
                generation=generation,
                summary=output.narrative,
                insights=output.key_insights,
                concerns=output.key_concerns,
                recommendations=output.recommendations,
            )

        return stats

    # ========================================================================
    # ORCHESTRATED PASSES
    # ========================================================================

    async def run_discovery_pass(
        self,
        fragments: Optional[list[Fragment]] = None,
        focus_area: Optional[str] = None,
        agents: Optional[list[AgentArchetype]] = None,
        batch_size: int = 20,
    ) -> dict:
        """
        Run a complete discovery pass with all agents (or a subset).

        The standard order is:
        1. Cataloguer  â€” map what exists
        2. Storyteller â€” trace what happens
        3. Sceptic     â€” challenge what we think we know
        4. Archaeologist â€” understand how it evolved
        5. Empath      â€” surface the human signals
        6. Synthesiser â€” integrate everything into a world model

        This order matters: each agent builds on previous agents' work.
        """
        if agents is None:
            agents = [
                AgentArchetype.CATALOGUER,
                AgentArchetype.STORYTELLER,
                AgentArchetype.SCEPTIC,
                AgentArchetype.ARCHAEOLOGIST,
                AgentArchetype.EMPATH,
                AgentArchetype.SYNTHESISER,
            ]

        results = {}
        for archetype in agents:
            result = await self.run_agent(
                archetype,
                fragments=fragments,
                focus_area=focus_area,
                batch_size=batch_size,
            )
            results[archetype.value] = result

        return results

    async def synthesise(self) -> SynthesiserOutput:
        """Run just the Synthesiser to update the world model."""
        result = await self.run_agent(AgentArchetype.SYNTHESISER)
        return result.get("output")

    # ========================================================================
    # STATUS & INTROSPECTION
    # ========================================================================

    async def status_report(self) -> dict:
        """Generate a status report of the brain's current state."""
        stats = await self.db.get_graph_stats()
        world = await self.db.get_current_world_model()
        low_conf = await self.db.get_low_confidence_entities(0.3)
        open_q = await self.db.get_open_questions()
        orphans = await self.db.get_orphan_fragments()

        return {
            "graph_stats": stats,
            "world_model": {
                "exists": world is not None,
                "version": world.get("version") if world else 0,
                "maturity": world.get("maturity") if world else "none",
                "overall_confidence": world.get("overall_confidence") if world else 0,
            },
            "health": {
                "low_confidence_entities": len(low_conf),
                "open_questions": len(open_q),
                "orphan_fragments": len(orphans),
                "critical_questions": len([
                    q for q in open_q if q.get("priority") == "critical"
                ]),
            },
            "investigation_priorities": {
                "low_confidence_entities": [
                    {"name": e.get("name"), "confidence": e.get("confidence")}
                    for e in low_conf[:5]
                ],
                "critical_questions": [
                    q.get("text")
                    for q in open_q
                    if q.get("priority") == "critical"
                ][:5],
            },
        }

    async def readiness_check(self) -> dict:
        """
        Assess readiness to crystallise into a fixed schema.

        Returns scores across multiple dimensions.
        """
        stats = await self.db.get_graph_stats()
        world = await self.db.get_current_world_model()

        entity_count = stats.get("entities", 0)
        conf_dist = stats.get("confidence_distribution", {})
        mean_conf = conf_dist.get("mean_confidence", 0) if conf_dist else 0
        open_q = stats.get("questions_open", 0)
        contradictions = stats.get("contradictions_open", 0)

        # Calculate readiness scores
        coverage = min(1.0, entity_count / 20) if entity_count > 0 else 0
        confidence = mean_conf
        clarity = max(0, 1.0 - (contradictions / max(entity_count, 1)))
        completeness = max(0, 1.0 - (open_q / max(entity_count * 2, 1)))

        overall = (coverage * 0.2 + confidence * 0.3 + clarity * 0.25 + completeness * 0.25)

        return {
            "overall_readiness": round(overall, 2),
            "dimensions": {
                "coverage": round(coverage, 2),
                "confidence": round(confidence, 2),
                "clarity": round(clarity, 2),
                "completeness": round(completeness, 2),
            },
            "recommendation": (
                "Ready to crystallise" if overall > 0.75
                else "Getting close â€” focus on resolving contradictions and open questions"
                if overall > 0.5
                else "More discovery passes needed"
                if overall > 0.25
                else "Early stages â€” keep running discovery passes"
            ),
            "world_model_maturity": world.get("maturity") if world else "none",
            "blockers": {
                "open_contradictions": contradictions,
                "critical_questions": stats.get("questions_open", 0),
            },
        }
