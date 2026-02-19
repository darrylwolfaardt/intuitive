"""
Core models for the Intuitive Brain system.

These models define the structured outputs that agents produce.
They map directly to the SurrealDB schema but are used as
PydanticAI structured output types for agent responses.
"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


# ============================================================================
# ENUMS
# ============================================================================

class SourceType(str, Enum):
    DOCUMENTATION = "documentation"
    TRANSCRIPT = "transcript"
    CODE = "code"
    SCHEMA = "schema"
    CONFIG = "config"
    API = "api"
    COMMENT = "comment"
    MANUAL_NOTE = "manual_note"
    OTHER = "other"


class EntityKind(str, Enum):
    TABLE = "table"
    SERVICE = "service"
    API_ENDPOINT = "api_endpoint"
    FUNCTION = "function"
    MODULE = "module"
    CLASS_ = "class"
    BUSINESS_CONCEPT = "business_concept"
    USER_ROLE = "user_role"
    PROCESS = "process"
    RULE = "rule"
    CONFIG = "config"
    EXTERNAL_SYSTEM = "external_system"
    DATA_STORE = "data_store"
    QUEUE = "queue"
    EVENT = "event"
    UNKNOWN = "unknown"


class EntityStatus(str, Enum):
    PROPOSED = "proposed"
    CONFIRMED = "confirmed"
    CONTRADICTED = "contradicted"
    MERGED = "merged"
    DEPRECATED = "deprecated"


class RelationshipType(str, Enum):
    CALLS = "calls"
    READS_FROM = "reads_from"
    WRITES_TO = "writes_to"
    DEPENDS_ON = "depends_on"
    TRIGGERS = "triggers"
    IMPLEMENTS = "implements"
    CONTAINS = "contains"
    SUCCEEDS = "succeeds"
    OVERRIDES = "overrides"
    SEEMS_RELATED = "seems_related"
    MIGHT_REPLACE = "might_replace"
    CONTRADICTS = "contradicts"


class TruthVersion(str, Enum):
    """Which version of reality a piece of evidence represents."""
    INTENDED = "intended"       # what docs/specs say should happen
    UNDERSTOOD = "understood"   # what people think happens
    ACTUAL = "actual"           # what the code actually does
    ASPIRATIONAL = "aspirational"  # what people wish it did
    HISTORICAL = "historical"   # what it used to do


class StepType(str, Enum):
    ACTION = "action"
    DECISION = "decision"
    BRANCH = "branch"
    EXCEPTION = "exception"
    ESCALATION = "escalation"
    WAIT = "wait"
    UNKNOWN = "unknown"


class PainType(str, Enum):
    WORKAROUND = "workaround"
    MANUAL_PROCESS = "manual_process"
    KNOWN_BUG = "known_bug"
    PERFORMANCE = "performance"
    FRAGILITY = "fragility"
    CONFUSION = "confusion"
    TRIBAL_KNOWLEDGE = "tribal_knowledge"
    TECHNICAL_DEBT = "technical_debt"
    FEAR = "fear"


class QuestionCategory(str, Enum):
    MISSING_ENTITY = "missing_entity"
    MISSING_RELATIONSHIP = "missing_relationship"
    CONTRADICTORY_EVIDENCE = "contradictory_evidence"
    UNCLEAR_PURPOSE = "unclear_purpose"
    UNCLEAR_BEHAVIOUR = "unclear_behaviour"
    MISSING_CONTEXT = "missing_context"
    ARCHITECTURAL_DECISION = "architectural_decision"
    BUSINESS_RULE = "business_rule"
    UNKNOWN = "unknown"


class Priority(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class WorldModelMaturity(str, Enum):
    EMBRYONIC = "embryonic"
    FORMING = "forming"
    COHERENT = "coherent"
    CRYSTALLISING = "crystallising"
    READY = "ready"


class AgentArchetype(str, Enum):
    CATALOGUER = "cataloguer"
    STORYTELLER = "storyteller"
    SCEPTIC = "sceptic"
    ARCHAEOLOGIST = "archaeologist"
    EMPATH = "empath"
    SYNTHESISER = "synthesiser"


# ============================================================================
# FRAGMENT (input to agents)
# ============================================================================

class Fragment(BaseModel):
    """A raw piece of ingested knowledge. Immutable once created."""
    id: Optional[str] = None
    source_type: SourceType
    source_ref: str
    content: str
    chunk_index: Optional[int] = None
    tags: list[str] = Field(default_factory=list)
    ingested_at: Optional[datetime] = None


# ============================================================================
# AGENT OUTPUT MODELS (what agents produce)
# ============================================================================

class ProposedEntity(BaseModel):
    """An entity proposed by an agent during discovery."""
    name: str
    kind: EntityKind
    description: Optional[str] = None
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    aliases: list[str] = Field(default_factory=list)
    properties: dict = Field(default_factory=dict)
    evidence_fragment_ids: list[str] = Field(
        default_factory=list,
        description="IDs of fragments that evidence this entity"
    )
    reasoning: str = Field(
        description="Why the agent believes this entity exists"
    )


class ProposedRelationship(BaseModel):
    """A relationship between entities proposed by an agent."""
    from_entity: str = Field(description="Name or ID of source entity")
    to_entity: str = Field(description="Name or ID of target entity")
    relationship_type: RelationshipType
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    notes: Optional[str] = None
    evidence_fragment_ids: list[str] = Field(default_factory=list)
    reasoning: str


class ProposedProcessStep(BaseModel):
    """A step in a process sequence discovered by the Storyteller."""
    process_name: str
    step_number: int
    description: str
    step_type: StepType = StepType.ACTION
    actor: Optional[str] = None  # entity name
    condition: Optional[str] = None
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    evidence_fragment_ids: list[str] = Field(default_factory=list)


class ProposedQuestion(BaseModel):
    """A knowledge gap identified by an agent."""
    text: str
    category: QuestionCategory = QuestionCategory.UNKNOWN
    priority: Priority = Priority.MEDIUM
    related_entities: list[str] = Field(
        default_factory=list,
        description="Names of entities this question relates to"
    )
    reasoning: str


class ProposedContradiction(BaseModel):
    """A contradiction between sources identified by the Sceptic."""
    description: str
    truth_version_a: TruthVersion
    truth_version_b: TruthVersion
    severity: Priority = Priority.MEDIUM
    evidence_fragment_ids: list[str] = Field(default_factory=list)
    related_entities: list[str] = Field(default_factory=list)
    reasoning: str


class ProposedPainPoint(BaseModel):
    """A pain point, workaround, or warning detected by the Empath."""
    description: str
    pain_type: PainType
    severity: Priority = Priority.MEDIUM
    quote: Optional[str] = Field(
        None,
        description="Verbatim quote from transcript if available"
    )
    related_entities: list[str] = Field(default_factory=list)
    evidence_fragment_ids: list[str] = Field(default_factory=list)
    emotional_signal: Optional[str] = Field(
        None,
        description="The emotional cue that flagged this: frustration, fear, resignation, pride, etc."
    )


class ProposedTemporalLayer(BaseModel):
    """An archaeological stratum identified in the system's evolution."""
    name: str
    estimated_period: Optional[str] = None  # "early", "mid-life", "recent"
    description: str
    indicators: list[str] = Field(default_factory=list)
    related_entities: list[str] = Field(default_factory=list)
    evidence_fragment_ids: list[str] = Field(default_factory=list)


# ============================================================================
# COMPOSITE AGENT OUTPUTS
# ============================================================================

class CataloguerOutput(BaseModel):
    """What the Cataloguer produces from a set of fragments."""
    entities: list[ProposedEntity] = Field(default_factory=list)
    relationships: list[ProposedRelationship] = Field(default_factory=list)
    questions: list[ProposedQuestion] = Field(default_factory=list)
    summary: str = Field(description="Brief summary of what was catalogued")


class StorytellerOutput(BaseModel):
    """What the Storyteller produces from a set of fragments."""
    processes: list[ProposedProcessStep] = Field(default_factory=list)
    relationships: list[ProposedRelationship] = Field(default_factory=list)
    questions: list[ProposedQuestion] = Field(default_factory=list)
    narrative: str = Field(
        description="A prose narrative of the processes discovered"
    )


class ProposedResolution(BaseModel):
    """A proposed answer to an existing open question."""
    question_text: str = Field(
        description="The text of the open question being answered (must match exactly)"
    )
    answer: str = Field(
        description="The proposed answer based on evidence"
    )
    confidence: float = Field(ge=0.0, le=1.0, default=0.5)
    evidence_fragment_ids: list[str] = Field(default_factory=list)
    reasoning: str


class ScepticOutput(BaseModel):
    """What the Sceptic produces from examining fragments and current graph state."""
    contradictions: list[ProposedContradiction] = Field(default_factory=list)
    questions: list[ProposedQuestion] = Field(default_factory=list)
    resolved_questions: list[ProposedResolution] = Field(
        default_factory=list,
        description="Open questions that can now be answered based on evidence"
    )
    challenged_entities: list[str] = Field(
        default_factory=list,
        description="Entity names whose confidence should be lowered"
    )
    reinforced_entities: list[str] = Field(
        default_factory=list,
        description="Entity names whose confidence should be raised"
    )
    summary: str


class ArchaeologistOutput(BaseModel):
    """What the Archaeologist produces from examining the system's evolution."""
    temporal_layers: list[ProposedTemporalLayer] = Field(default_factory=list)
    relationships: list[ProposedRelationship] = Field(default_factory=list)
    questions: list[ProposedQuestion] = Field(default_factory=list)
    evolution_narrative: str = Field(
        description="A narrative of how the system evolved over time"
    )


class EmpathOutput(BaseModel):
    """What the Empath produces from examining transcripts and human-facing content."""
    pain_points: list[ProposedPainPoint] = Field(default_factory=list)
    questions: list[ProposedQuestion] = Field(default_factory=list)
    emotional_landscape: str = Field(
        description="Summary of the emotional topology of the system's users/maintainers"
    )


class SynthesiserOutput(BaseModel):
    """What the Synthesiser produces: the world model."""
    narrative: str = Field(
        description="The 'world prompt' — current best understanding of the system"
    )
    system_type: Optional[str] = Field(
        None,
        description="Best guess at what kind of system this is"
    )
    subsystems: list[str] = Field(
        default_factory=list,
        description="Major subsystems identified"
    )
    overall_confidence: float = Field(ge=0.0, le=1.0, default=0.1)
    maturity: WorldModelMaturity = WorldModelMaturity.EMBRYONIC
    key_insights: list[str] = Field(default_factory=list)
    key_concerns: list[str] = Field(default_factory=list)
    open_questions_summary: str = Field(
        default="No questions yet",
        description="Summary of the most important open questions"
    )
    recommendations: list[str] = Field(
        default_factory=list,
        description="What should be investigated next"
    )


# ============================================================================
# AGENT CONTEXT (what agents receive as context)
# ============================================================================

class AgentContext(BaseModel):
    """Context provided to an agent for a processing pass."""
    world_model: Optional[str] = Field(
        None,
        description="Current world model narrative, if one exists"
    )
    generation: int = Field(
        default=1,
        description="Current pass number"
    )
    fragments: list[Fragment] = Field(
        description="Fragments to process in this pass"
    )
    existing_entities: list[dict] = Field(
        default_factory=list,
        description="Entities already discovered (for deduplication and context)"
    )
    existing_questions: list[dict] = Field(
        default_factory=list,
        description="Open questions (so agents don't duplicate)"
    )
    focus_area: Optional[str] = Field(
        None,
        description="Optional focus area to narrow the agent's attention"
    )
