# 🧠 Intuitive Brain

**A graph-based system discovery engine that reverse-engineers complex applications using AI agent archetypes modelled on expert business analysts.**

## Concept

When an experienced BA walks into a room to understand a complex system, they don't fill in templates — they *listen*, hold multiple competing models, and gradually converge on understanding. This system replicates that process using:

- **SurrealDB** as a graph knowledge base (the "brain")
- **PydanticAI agents** as specialised analyst archetypes
- **Multi-pass discovery** that deepens understanding over iterations

## Architecture

```
┌──────────────────────────────────────────────────────┐
│                   ORCHESTRATOR                        │
│  Manages passes, sequences agents, tracks readiness   │
└──────────┬───────────────────────────────┬───────────┘
           │                               │
    ┌──────▼──────┐                 ┌──────▼──────┐
    │  INGESTION  │                 │   AGENTS    │
    │             │                 │             │
    │ Files       │                 │ Cataloguer  │
    │ Transcripts │    ┌────────┐  │ Storyteller │
    │ Code        ├───►│ Surreal├──► Sceptic     │
    │ Notes       │    │   DB   │  │ Archaeolog. │
    │             │    │ (Brain)│  │ Empath      │
    └─────────────┘    └────────┘  │ Synthesiser │
                                   └─────────────┘
```

## Agent Archetypes

| Agent | Lens | Produces |
|-------|------|----------|
| **Cataloguer** | What exists | Entities, structural relationships |
| **Storyteller** | What happens | Process flows, sequences, decisions |
| **Sceptic** | What doesn't add up | Contradictions, questions, confidence adjustments |
| **Archaeologist** | How it evolved | Temporal layers, migration patterns |
| **Empath** | How people feel about it | Pain points, workarounds, tribal knowledge |
| **Synthesiser** | The big picture | World model narrative, readiness assessment |

## The Discovery Cycle

```
    Ingest Fragments
          │
          ▼
    ┌─ Cataloguer ──► entities + relationships
    │  Storyteller ──► processes + sequences
    │  Sceptic ──────► contradictions + questions
    │  Archaeologist ► temporal layers
    │  Empath ───────► pain points
    │  Synthesiser ──► world model (v.N)
    │         │
    │         ▼
    │   World Model becomes context
    │   for the NEXT pass
    │         │
    └─────────┘  (repeat until crystallised)
```

Each pass deepens understanding. The Synthesiser's world model becomes
the context prompt for all agents in the next pass, creating a
feedback loop of increasing clarity.

## Key Design Decisions

**Fragments are immutable evidence.** Agents create *new* nodes that link
back to fragments — they never modify the raw material. This means you
can always ask "why does the brain think X?" and trace back to source.

**Every node carries confidence.** Nothing is asserted as truth. The
Sceptic actively challenges confidence scores. This honest uncertainty
is more valuable than false certainty.

**Questions are first-class citizens.** The `question` table IS your
investigation backlog. The brain knows what it doesn't know.

**Contradictions are features, not bugs.** When docs say one thing and
code does another, that's critical information for a rebuild. The three
"truth versions" (intended, understood, actual) capture this.

**Pain points are the most valuable signals.** Where people feel pain
is where the system fails its users — and where the rebuild must
improve most.

## Setup

### Prerequisites

- Python 3.11+
- SurrealDB 2.x running (`surreal start --user root --pass root`)
- Anthropic API key (for PydanticAI agents)

### Install

```bash
pip install pydantic-ai surrealdb pydantic
export ANTHROPIC_API_KEY="your-key"
export SURREAL_URL="ws://localhost:8000/rpc"
export SURREAL_USER="root"
export SURREAL_PASS="root"
```

### Run

```bash
cd intuitive-brain
python main.py
```

### Quick Start

```
🧠 > init                           # Set up schema
🧠 > ingest                         # Point to your docs directory
  Path: /path/to/extracted/docs
🧠 > transcript                     # Ingest conversation transcripts
  Path: /path/to/transcript.txt
🧠 > discover                       # Run all 6 agents
🧠 > status                         # See what the brain knows
🧠 > world                          # Read the world model
🧠 > questions                      # See what's still unknown
🧠 > readiness                      # Check if ready to crystallise
```

### Programmatic Usage

```python
import asyncio
from core.database import BrainDB
from core.ingest import ingest_directory, ingest_transcript
from core.models import AgentArchetype
from orchestrator import BrainOrchestrator

async def run():
    db = BrainDB()
    await db.connect()
    brain = BrainOrchestrator(db)
    await brain.initialize()

    # Ingest everything
    docs = ingest_directory("/path/to/docs")
    transcripts = ingest_transcript("/path/to/conversations.txt")
    await brain.ingest_fragments(docs + transcripts)

    # Run discovery passes until satisfied
    for i in range(3):
        print(f"\n=== Discovery Pass {i+1} ===")
        await brain.run_discovery_pass()

        # Check progress
        readiness = await brain.readiness_check()
        print(f"Readiness: {readiness['overall_readiness']:.0%}")
        if readiness['overall_readiness'] > 0.75:
            break

    # Get the final world model
    world = await db.get_current_world_model()
    print(world['narrative'])

asyncio.run(run())
```

## Schema Crystallisation

When `readiness_check()` reports high scores across all dimensions,
the high-confidence entities and relationships in the brain essentially
*are* your schema. You can query them:

```sql
-- Get all high-confidence entities grouped by kind
SELECT kind, name, description, confidence
FROM entity
WHERE confidence > 0.7 AND status IN ['proposed', 'confirmed']
ORDER BY kind, confidence DESC;

-- Get the relationship map
SELECT
  in.name AS from_entity,
  out.name AS to_entity,
  confidence
FROM calls, reads_from, writes_to, depends_on, triggers, contains
WHERE confidence > 0.6;

-- Get the process map
SELECT process_name, step_number, description, step_type
FROM process_step
WHERE confidence > 0.5
ORDER BY process_name, step_number;
```

## Project Structure

```
intuitive-brain/
├── main.py                  # CLI entry point
├── orchestrator.py          # Agent sequencing & pass management
├── schema.surql             # SurrealDB schema definition
├── core/
│   ├── models.py            # Pydantic models (shared types)
│   ├── database.py          # SurrealDB client wrapper
│   └── ingest.py            # Fragment ingestion utilities
├── agents/
│   └── archetypes.py        # PydanticAI agent definitions + tools
└── prompts/
    └── archetypes.py        # System prompts for each agent personality
```
