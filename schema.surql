-- ============================================================================
-- INTUITIVE BRAIN - SurrealDB Schema (Fuzzy Discovery Phase)
-- ============================================================================
-- This schema is deliberately loose. We define just enough structure to be
-- queryable while leaving room for the unexpected. SurrealDB's schemaless
-- mode lets us attach arbitrary fields to any record.
-- ============================================================================

-- ----------------------------------------------------------------------------
-- NAMESPACE & DATABASE
-- ----------------------------------------------------------------------------
DEFINE NAMESPACE IF NOT EXISTS brain;
USE NS brain;
DEFINE DATABASE IF NOT EXISTS discovery;
USE DB discovery;

-- ----------------------------------------------------------------------------
-- FRAGMENTS: Raw evidence from all sources
-- ----------------------------------------------------------------------------
-- A fragment is the atomic unit of ingested knowledge. Everything traces back
-- to fragments. They are immutable once created — agents create new nodes
-- that LINK to fragments, never modify them.
-- ----------------------------------------------------------------------------
DEFINE TABLE fragment SCHEMALESS;

DEFINE FIELD source_type ON fragment TYPE string
  ASSERT $value IN ['documentation', 'transcript', 'code', 'schema', 'config', 'api', 'comment', 'manual_note', 'other'];
DEFINE FIELD source_ref ON fragment TYPE string;          -- file path, URL, transcript ID
DEFINE FIELD content ON fragment TYPE string;             -- raw text content
DEFINE FIELD content_embedding ON fragment TYPE option<array<float>>;  -- vector embedding
DEFINE FIELD chunk_index ON fragment TYPE option<int>;    -- position within source
DEFINE FIELD ingested_at ON fragment TYPE datetime DEFAULT time::now();
DEFINE FIELD tags ON fragment TYPE option<array<string>>; -- loose tagging

DEFINE INDEX fragment_content_idx ON fragment FIELDS content;
DEFINE INDEX fragment_source_type_idx ON fragment FIELDS source_type;

-- ----------------------------------------------------------------------------
-- ENTITIES: Discovered things that exist in the system
-- ----------------------------------------------------------------------------
-- Entities are proposed by agents, not asserted as truth. They carry
-- confidence and status to reflect the fuzzy nature of early discovery.
-- ----------------------------------------------------------------------------
DEFINE TABLE entity SCHEMALESS;

DEFINE FIELD name ON entity TYPE string;
DEFINE FIELD kind ON entity TYPE string
  ASSERT $value IN [
    'table', 'service', 'api_endpoint', 'function', 'module', 'class',
    'business_concept', 'user_role', 'process', 'rule', 'config',
    'external_system', 'data_store', 'queue', 'event', 'unknown'
  ];
DEFINE FIELD description ON entity TYPE option<string>;
DEFINE FIELD confidence ON entity TYPE float DEFAULT 0.5
  ASSERT $value >= 0.0 AND $value <= 1.0;
DEFINE FIELD status ON entity TYPE string DEFAULT 'proposed'
  ASSERT $value IN ['proposed', 'confirmed', 'contradicted', 'merged', 'deprecated'];
DEFINE FIELD discovered_by ON entity TYPE string;         -- which agent archetype
DEFINE FIELD generation ON entity TYPE int DEFAULT 1;     -- which pass number
DEFINE FIELD aliases ON entity TYPE option<array<string>>;-- different names for same thing
DEFINE FIELD properties ON entity TYPE option<object>;    -- flexible property bag
DEFINE FIELD created_at ON entity TYPE datetime DEFAULT time::now();
DEFINE FIELD updated_at ON entity TYPE datetime DEFAULT time::now();

DEFINE INDEX entity_name_idx ON entity FIELDS name;
DEFINE INDEX entity_kind_idx ON entity FIELDS kind;
DEFINE INDEX entity_confidence_idx ON entity FIELDS confidence;
DEFINE INDEX entity_status_idx ON entity FIELDS status;

-- ----------------------------------------------------------------------------
-- RELATIONSHIPS: How entities connect (graph edges as records)
-- ----------------------------------------------------------------------------
-- We use SurrealDB's RELATE syntax at query time, but define the edge
-- tables here so agents can create typed relationships.
-- ----------------------------------------------------------------------------
DEFINE TABLE calls SCHEMALESS;          -- A calls/invokes B
DEFINE TABLE reads_from SCHEMALESS;     -- A reads data from B
DEFINE TABLE writes_to SCHEMALESS;      -- A writes data to B
DEFINE TABLE depends_on SCHEMALESS;     -- A depends on B
DEFINE TABLE triggers SCHEMALESS;       -- A triggers B
DEFINE TABLE implements SCHEMALESS;     -- A implements business rule B
DEFINE TABLE contains SCHEMALESS;       -- A contains B (parent-child)
DEFINE TABLE succeeds SCHEMALESS;       -- A comes after B in a process
DEFINE TABLE overrides SCHEMALESS;      -- A overrides/replaces B
DEFINE TABLE seems_related SCHEMALESS;  -- soft: A seems related to B (fuzzy)
DEFINE TABLE might_replace SCHEMALESS;  -- soft: A might be replacing B
DEFINE TABLE contradicts SCHEMALESS;    -- A contradicts B

-- Common fields on all relationship tables
-- (SurrealDB graph edges automatically get in/out fields)
-- Agents should set these when creating edges:
--   confidence: float 0-1
--   discovered_by: string (agent archetype)
--   generation: int (pass number)
--   evidence: array<record<fragment>> (links to source fragments)
--   notes: optional string

-- ----------------------------------------------------------------------------
-- PROCESS STEPS: Behavioural sequences
-- ----------------------------------------------------------------------------
-- The Storyteller agent constructs these to represent "what happens when..."
-- They form chains via the succeeds relationship.
-- ----------------------------------------------------------------------------
DEFINE TABLE process_step SCHEMALESS;

DEFINE FIELD process_name ON process_step TYPE string;    -- which process this belongs to
DEFINE FIELD step_number ON process_step TYPE int;
DEFINE FIELD description ON process_step TYPE string;
DEFINE FIELD step_type ON process_step TYPE string DEFAULT 'action'
  ASSERT $value IN ['action', 'decision', 'branch', 'exception', 'escalation', 'wait', 'unknown'];
DEFINE FIELD actor ON process_step TYPE option<record<entity>>;  -- who/what performs this step
DEFINE FIELD condition ON process_step TYPE option<string>;       -- for decision/branch steps
DEFINE FIELD confidence ON process_step TYPE float DEFAULT 0.5;
DEFINE FIELD discovered_by ON process_step TYPE string;
DEFINE FIELD generation ON process_step TYPE int DEFAULT 1;
DEFINE FIELD created_at ON process_step TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- QUESTIONS: Knowledge gaps and unknowns
-- ----------------------------------------------------------------------------
-- These are first-class citizens, not afterthoughts. The Sceptic agent
-- generates these aggressively. They ARE the investigation backlog.
-- ----------------------------------------------------------------------------
DEFINE TABLE question SCHEMALESS;

DEFINE FIELD text ON question TYPE string;                -- the actual question
DEFINE FIELD category ON question TYPE string DEFAULT 'unknown'
  ASSERT $value IN [
    'missing_entity', 'missing_relationship', 'contradictory_evidence',
    'unclear_purpose', 'unclear_behaviour', 'missing_context',
    'architectural_decision', 'business_rule', 'unknown'
  ];
DEFINE FIELD priority ON question TYPE string DEFAULT 'medium'
  ASSERT $value IN ['critical', 'high', 'medium', 'low'];
DEFINE FIELD status ON question TYPE string DEFAULT 'open'
  ASSERT $value IN ['open', 'investigating', 'answered', 'wont_answer'];
DEFINE FIELD answer ON question TYPE option<string>;
DEFINE FIELD raised_by ON question TYPE string;           -- which agent archetype
DEFINE FIELD generation ON question TYPE int DEFAULT 1;
DEFINE FIELD created_at ON question TYPE datetime DEFAULT time::now();
DEFINE FIELD resolved_at ON question TYPE option<datetime>;

DEFINE INDEX question_status_idx ON question FIELDS status;
DEFINE INDEX question_priority_idx ON question FIELDS priority;

-- ----------------------------------------------------------------------------
-- CONTRADICTIONS: Where evidence conflicts
-- ----------------------------------------------------------------------------
DEFINE TABLE contradiction SCHEMALESS;

DEFINE FIELD description ON contradiction TYPE string;
DEFINE FIELD truth_version_a ON contradiction TYPE string
  ASSERT $value IN ['intended', 'understood', 'actual', 'aspirational', 'historical'];
DEFINE FIELD truth_version_b ON contradiction TYPE string
  ASSERT $value IN ['intended', 'understood', 'actual', 'aspirational', 'historical'];
DEFINE FIELD resolution ON contradiction TYPE option<string>;
DEFINE FIELD status ON contradiction TYPE string DEFAULT 'open'
  ASSERT $value IN ['open', 'resolved', 'accepted_divergence'];
DEFINE FIELD severity ON contradiction TYPE string DEFAULT 'medium'
  ASSERT $value IN ['critical', 'high', 'medium', 'low'];
DEFINE FIELD raised_by ON contradiction TYPE string;
DEFINE FIELD generation ON contradiction TYPE int DEFAULT 1;
DEFINE FIELD created_at ON contradiction TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- PAIN POINTS: Workarounds, frustrations, warnings
-- ----------------------------------------------------------------------------
DEFINE TABLE pain_point SCHEMALESS;

DEFINE FIELD description ON pain_point TYPE string;
DEFINE FIELD pain_type ON pain_point TYPE string
  ASSERT $value IN ['workaround', 'manual_process', 'known_bug', 'performance',
                     'fragility', 'confusion', 'tribal_knowledge', 'technical_debt', 'fear'];
DEFINE FIELD severity ON pain_point TYPE string DEFAULT 'medium'
  ASSERT $value IN ['critical', 'high', 'medium', 'low'];
DEFINE FIELD quote ON pain_point TYPE option<string>;     -- verbatim from transcript
DEFINE FIELD discovered_by ON pain_point TYPE string;
DEFINE FIELD generation ON pain_point TYPE int DEFAULT 1;
DEFINE FIELD created_at ON pain_point TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- TEMPORAL LAYERS: Archaeological strata
-- ----------------------------------------------------------------------------
DEFINE TABLE temporal_layer SCHEMALESS;

DEFINE FIELD name ON temporal_layer TYPE string;          -- e.g. "original build", "v2 migration"
DEFINE FIELD estimated_period ON temporal_layer TYPE option<string>;  -- "early", "mid-life", "recent"
DEFINE FIELD description ON temporal_layer TYPE string;
DEFINE FIELD indicators ON temporal_layer TYPE option<array<string>>; -- what suggests this era
DEFINE FIELD discovered_by ON temporal_layer TYPE string;
DEFINE FIELD generation ON temporal_layer TYPE int DEFAULT 1;
DEFINE FIELD created_at ON temporal_layer TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- REFLECTIONS: The AI's self-assessment over time
-- ----------------------------------------------------------------------------
DEFINE TABLE reflection SCHEMALESS;

DEFINE FIELD agent ON reflection TYPE string;             -- which archetype or 'synthesiser'
DEFINE FIELD generation ON reflection TYPE int;
DEFINE FIELD summary ON reflection TYPE string;           -- narrative assessment
DEFINE FIELD confidence_distribution ON reflection TYPE option<object>;  -- stats on confidence
DEFINE FIELD open_questions_count ON reflection TYPE option<int>;
DEFINE FIELD contradictions_count ON reflection TYPE option<int>;
DEFINE FIELD key_insights ON reflection TYPE option<array<string>>;
DEFINE FIELD key_concerns ON reflection TYPE option<array<string>>;
DEFINE FIELD recommendations ON reflection TYPE option<array<string>>;
DEFINE FIELD created_at ON reflection TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- WORLD MODEL: The synthesiser's periodic summary
-- ----------------------------------------------------------------------------
DEFINE TABLE world_model SCHEMALESS;

DEFINE FIELD version ON world_model TYPE int;
DEFINE FIELD narrative ON world_model TYPE string;        -- the "world prompt"
DEFINE FIELD system_type ON world_model TYPE option<string>;
DEFINE FIELD subsystem_count ON world_model TYPE option<int>;
DEFINE FIELD overall_confidence ON world_model TYPE float DEFAULT 0.0;
DEFINE FIELD maturity ON world_model TYPE string DEFAULT 'embryonic'
  ASSERT $value IN ['embryonic', 'forming', 'coherent', 'crystallising', 'ready'];
DEFINE FIELD created_at ON world_model TYPE datetime DEFAULT time::now();

-- ----------------------------------------------------------------------------
-- UNIVERSAL EVIDENCE EDGE: Links any node back to its source fragments
-- ----------------------------------------------------------------------------
DEFINE TABLE evidenced_by SCHEMALESS;
-- Used as: RELATE entity:xyz -> evidenced_by -> fragment:abc
-- Fields: confidence, relevance, discovered_by, generation

-- ----------------------------------------------------------------------------
-- RELATES_TO: Generic soft link for the fuzzy phase
-- ----------------------------------------------------------------------------
DEFINE TABLE relates_to SCHEMALESS;
-- Used as: RELATE question:xyz -> relates_to -> entity:abc
-- Or: RELATE pain_point:xyz -> relates_to -> entity:abc
-- Fields: relationship_type, notes, discovered_by, generation

