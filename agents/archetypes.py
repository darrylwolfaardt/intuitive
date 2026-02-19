"""
PydanticAI agent implementations for each BA archetype.

Each agent is a configured PydanticAI Agent with:
- A specific system prompt (from prompts/archetypes.py)
- A structured output type (from core/models.py)
- Tools for querying the brain's current state
"""

from __future__ import annotations

import json
from typing import Optional

from pydantic_ai import Agent, RunContext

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
from prompts.archetypes import (
    ARCHAEOLOGIST_PROMPT,
    CATALOGUER_PROMPT,
    EMPATH_PROMPT,
    SCEPTIC_PROMPT,
    SOCRATIC_PROMPT,
    STORYTELLER_PROMPT,
    SYNTHESISER_PROMPT,
)


# ============================================================================
# DEPENDENCY: Shared context that agents can access via tools
# ============================================================================

class AgentDependencies:
    """Dependencies injected into all agents at runtime."""

    def __init__(self, db: BrainDB, context: AgentContext):
        self.db = db
        self.context = context


# ============================================================================
# HELPER: Format context into a user message
# ============================================================================

def _build_user_message(context: AgentContext) -> str:
    """Build the user message from the agent context."""
    parts = []

    # World model (if exists)
    if context.world_model:
        parts.append(
            f"## CURRENT WORLD MODEL\n\n{context.world_model}\n"
        )
    else:
        parts.append(
            "## CURRENT WORLD MODEL\n\nNo world model exists yet. "
            "This is an early discovery pass.\n"
        )

    # Generation
    parts.append(f"## PASS NUMBER: {context.generation}\n")

    # Focus area
    if context.focus_area:
        parts.append(
            f"## FOCUS AREA\n\nPlease pay special attention to: "
            f"{context.focus_area}\n"
        )

    # Existing entities (summary)
    if context.existing_entities:
        entity_lines = []
        for e in context.existing_entities[:50]:  # Limit for context window
            entity_lines.append(
                f"  - {e['name']} ({e['kind']}) "
                f"[confidence: {e['confidence']:.1f}, status: {e['status']}]"
            )
        parts.append(
            f"## EXISTING ENTITIES ({len(context.existing_entities)} total, "
            f"showing top 50)\n\n" + "\n".join(entity_lines) + "\n"
        )

    # Open questions (summary)
    if context.existing_questions:
        q_lines = []
        for q in context.existing_questions[:20]:
            q_lines.append(
                f"  - [{q['priority']}] {q['text']}"
            )
        parts.append(
            f"## OPEN QUESTIONS ({len(context.existing_questions)} total, "
            f"showing top 20)\n\n" + "\n".join(q_lines) + "\n"
        )

    # Fragments to process
    parts.append(f"## FRAGMENTS TO PROCESS ({len(context.fragments)} fragments)\n")
    for i, f in enumerate(context.fragments):
        parts.append(
            f"### Fragment {f.id or i} "
            f"[source: {f.source_type.value}, ref: {f.source_ref}]\n"
            f"{f.content}\n"
            f"---\n"
        )

    return "\n".join(parts)


# ============================================================================
# AGENT DEFINITIONS
# ============================================================================

# --- THE CATALOGUER ---

cataloguer_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=CATALOGUER_PROMPT,
    output_type=CataloguerOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@cataloguer_agent.tool
async def search_existing_entities(
    ctx: RunContext[AgentDependencies], name: str
) -> str:
    """Search for an entity that may already exist in the brain."""
    entity = await ctx.deps.db.find_entity_by_name(name)
    if entity:
        return json.dumps({
            "found": True,
            "name": entity["name"],
            "kind": entity.get("kind"),
            "confidence": entity.get("confidence"),
            "description": entity.get("description"),
        })
    return json.dumps({"found": False})


@cataloguer_agent.tool
async def search_fragments_by_keyword(
    ctx: RunContext[AgentDependencies], keyword: str
) -> str:
    """Search fragments for a keyword to find additional evidence."""
    results = await ctx.deps.db.search_fragments(keyword, limit=5)
    return json.dumps([
        {"id": str(r.get("id", "")), "content": r.get("content", "")[:300]}
        for r in results
    ])


# --- THE STORYTELLER ---

storyteller_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=STORYTELLER_PROMPT,
    output_type=StorytellerOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@storyteller_agent.tool
async def get_entity_connections(
    ctx: RunContext[AgentDependencies], entity_name: str
) -> str:
    """Get the known connections of an entity to understand its role in processes."""
    neighborhood = await ctx.deps.db.get_entity_neighborhood(entity_name)
    return json.dumps(neighborhood, default=str)


@storyteller_agent.tool
async def search_for_process_evidence(
    ctx: RunContext[AgentDependencies], process_keyword: str
) -> str:
    """Search fragments for evidence about a specific process or workflow."""
    results = await ctx.deps.db.search_fragments(process_keyword, limit=5)
    return json.dumps([
        {"id": str(r.get("id", "")), "content": r.get("content", "")[:500]}
        for r in results
    ])


# --- THE SCEPTIC ---

sceptic_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=SCEPTIC_PROMPT,
    output_type=ScepticOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@sceptic_agent.tool
async def get_entity_evidence(
    ctx: RunContext[AgentDependencies], entity_name: str
) -> str:
    """Get all evidence fragments for an entity to assess confidence."""
    entity = await ctx.deps.db.find_entity_by_name(entity_name)
    if not entity:
        return json.dumps({"error": f"Entity '{entity_name}' not found"})

    result = await ctx.deps.db._query(
        "SELECT ->evidenced_by->fragment AS fragments FROM ONLY $eid",
        {"eid": entity["id"]},
    )
    fragments = result[0].get("fragments", []) if result else []
    return json.dumps({"entity": entity_name, "evidence_count": len(fragments), "fragments": fragments}, default=str)


@sceptic_agent.tool
async def get_low_confidence_entities(
    ctx: RunContext[AgentDependencies], threshold: float = 0.4
) -> str:
    """Get entities with low confidence scores for scrutiny."""
    entities = await ctx.deps.db.get_low_confidence_entities(threshold)
    return json.dumps([
        {"name": e.get("name"), "kind": e.get("kind"), "confidence": e.get("confidence")}
        for e in entities[:20]
    ])


@sceptic_agent.tool
async def find_contradicting_fragments(
    ctx: RunContext[AgentDependencies], topic: str
) -> str:
    """Search for fragments about a topic to check for contradictions."""
    results = await ctx.deps.db.search_fragments(topic, limit=10)
    return json.dumps([
        {
            "id": str(r.get("id", "")),
            "source_type": r.get("source_type"),
            "content": r.get("content", "")[:500],
        }
        for r in results
    ])


# --- THE ARCHAEOLOGIST ---

archaeologist_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=ARCHAEOLOGIST_PROMPT,
    output_type=ArchaeologistOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@archaeologist_agent.tool
async def search_for_temporal_signals(
    ctx: RunContext[AgentDependencies], keyword: str
) -> str:
    """Search fragments for temporal signals (legacy, deprecated, migration, etc.)."""
    results = await ctx.deps.db.search_fragments(keyword, limit=10)
    return json.dumps([
        {
            "id": str(r.get("id", "")),
            "source_type": r.get("source_type"),
            "source_ref": r.get("source_ref"),
            "content": r.get("content", "")[:500],
        }
        for r in results
    ])


@archaeologist_agent.tool
async def get_entities_by_kind(
    ctx: RunContext[AgentDependencies], kind: str
) -> str:
    """Get all entities of a specific kind to compare patterns."""
    result = await ctx.deps.db._query(
        "SELECT name, kind, description, properties, confidence "
        "FROM entity WHERE kind = $kind ORDER BY confidence DESC",
        {"kind": kind},
    )
    entities = result
    return json.dumps(entities[:30], default=str)


# --- THE EMPATH ---

empath_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=EMPATH_PROMPT,
    output_type=EmpathOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@empath_agent.tool
async def get_transcript_fragments(
    ctx: RunContext[AgentDependencies], limit: int = 20
) -> str:
    """Get transcript fragments specifically (the Empath's primary source)."""
    results = await ctx.deps.db.get_fragments(source_type="transcript", limit=limit)
    return json.dumps([
        {"id": str(r.get("id", "")), "content": r.get("content", "")[:500]}
        for r in results
    ])


@empath_agent.tool
async def search_for_emotional_signals(
    ctx: RunContext[AgentDependencies], keyword: str
) -> str:
    """Search for fragments containing emotional or pain signals."""
    results = await ctx.deps.db.search_fragments(keyword, limit=10)
    return json.dumps([
        {
            "id": str(r.get("id", "")),
            "source_type": r.get("source_type"),
            "content": r.get("content", "")[:500],
        }
        for r in results
    ])


@empath_agent.tool
async def get_existing_pain_points(ctx: RunContext[AgentDependencies]) -> str:
    """Get pain points already identified to avoid duplication."""
    result = await ctx.deps.db._query(
        "SELECT description, pain_type, severity FROM pain_point "
        "ORDER BY created_at DESC LIMIT 20"
    )
    points = result
    return json.dumps(points, default=str)


# --- THE SYNTHESISER ---

synthesiser_agent = Agent(
    model="anthropic:claude-sonnet-4-20250514",
    system_prompt=SYNTHESISER_PROMPT,
    output_type=SynthesiserOutput,
    deps_type=AgentDependencies,
    retries=2,
)

@synthesiser_agent.tool
async def get_full_graph_stats(ctx: RunContext[AgentDependencies]) -> str:
    """Get comprehensive statistics about the current brain state."""
    stats = await ctx.deps.db.get_graph_stats()
    return json.dumps(stats, default=str)


@synthesiser_agent.tool
async def get_all_entities_summary(ctx: RunContext[AgentDependencies]) -> str:
    """Get a summary of all entities grouped by kind."""
    result = await ctx.deps.db._query(
        "SELECT kind, array::group(name) AS names, count() AS count, "
        "math::mean(confidence) AS avg_confidence "
        "FROM entity GROUP BY kind ORDER BY count DESC"
    )
    groups = result
    return json.dumps(groups, default=str)


@synthesiser_agent.tool
async def get_open_contradictions(ctx: RunContext[AgentDependencies]) -> str:
    """Get all unresolved contradictions."""
    result = await ctx.deps.db._query(
        "SELECT * FROM contradiction WHERE status = 'open' "
        "ORDER BY severity ASC"
    )
    return json.dumps(result, default=str)


@synthesiser_agent.tool
async def get_all_pain_points(ctx: RunContext[AgentDependencies]) -> str:
    """Get all identified pain points."""
    result = await ctx.deps.db._query(
        "SELECT * FROM pain_point ORDER BY severity ASC"
    )
    return json.dumps(result, default=str)


@synthesiser_agent.tool
async def get_process_map(ctx: RunContext[AgentDependencies]) -> str:
    """Get all discovered processes and their steps."""
    result = await ctx.deps.db._query(
        "SELECT process_name, array::sort(step_number) AS steps, "
        "count() AS step_count "
        "FROM process_step GROUP BY process_name ORDER BY step_count DESC"
    )
    return json.dumps(result, default=str)


@synthesiser_agent.tool
async def get_temporal_layers(ctx: RunContext[AgentDependencies]) -> str:
    """Get the archaeological layers identified in the system."""
    result = await ctx.deps.db._query(
        "SELECT * FROM temporal_layer ORDER BY created_at ASC"
    )
    return json.dumps(result, default=str)


@synthesiser_agent.tool
async def get_orphan_fragments(ctx: RunContext[AgentDependencies]) -> str:
    """Get fragments that haven't been linked to any knowledge."""
    orphans = await ctx.deps.db.get_orphan_fragments()
    return json.dumps([
        {"id": str(o.get("id", "")), "source_type": o.get("source_type"), "content": o.get("content", "")[:200]}
        for o in orphans[:20]
    ], default=str)


# ============================================================================
# AGENT REGISTRY
# ============================================================================

AGENT_REGISTRY = {
    AgentArchetype.CATALOGUER: cataloguer_agent,
    AgentArchetype.STORYTELLER: storyteller_agent,
    AgentArchetype.SCEPTIC: sceptic_agent,
    AgentArchetype.ARCHAEOLOGIST: archaeologist_agent,
    AgentArchetype.EMPATH: empath_agent,
    AgentArchetype.SYNTHESISER: synthesiser_agent,
}
