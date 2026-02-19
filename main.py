"""
Intuitive Brain â€” Main entry point.

Supports both interactive mode and direct CLI commands.

Usage:
    python main.py                                      # Interactive mode
    python main.py init                                 # Initialize schema
    python main.py ingest /path/to/docs                 # Ingest files
    python main.py ingest /path/to/chat.txt --transcript# Ingest transcript
    python main.py run cataloguer storyteller            # Run specific agents
    python main.py run cataloguer storyteller --focus "payments"
    python main.py discover                             # Run all agents
    python main.py discover --focus "authentication"
    python main.py synthesise                           # Update world model
    python main.py status                               # Brain status
    python main.py readiness                            # Crystallisation check
    python main.py world                                # Show world model
    python main.py questions                            # Show open questions
    python main.py questions --all                      # Include resolved
    python main.py resolve                              # Interactive resolve
    python main.py resolve 3 "Uses OAuth2 middleware"   # Direct resolve
    python main.py resolve 5 --dismiss                  # Dismiss a question
    python main.py resolve 3 --reopen                   # Reopen resolved question
    python main.py note "This module handles auth"      # Add manual note
"""

from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path

from core.database import BrainDB
from core.ingest import (
    create_manual_note,
    ingest_directory,
    ingest_file,
    ingest_transcript,
)
from core.models import AgentArchetype, Fragment
from orchestrator import BrainOrchestrator

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(name)s] %(levelname)s: %(message)s",
)
logger = logging.getLogger("intuitive-brain")

BANNER = """
    â•”â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•—
    â•‘           ðŸ§  INTUITIVE BRAIN                        â•‘
    â•‘           System Discovery Engine                    â•‘
    â•šâ•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
"""

VALID_AGENTS = [a.value for a in AgentArchetype]


# ============================================================================
# CLI ARGUMENT PARSING
# ============================================================================

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="ðŸ§  Intuitive Brain â€” System Discovery Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
examples:
  python main.py                                        Interactive mode
  python main.py init                                   Initialize schema
  python main.py ingest ./docs ./src                    Ingest multiple paths
  python main.py ingest ./chat.txt --transcript         Ingest transcript
  python main.py run cataloguer storyteller             Run two agents in order
  python main.py run cataloguer storyteller --focus "payment processing"
  python main.py discover                               Run all 6 agents
  python main.py discover --focus "authentication"      Focused full pass
  python main.py synthesise                             Update world model
  python main.py status                                 Brain status report
  python main.py readiness                              Crystallisation check
  python main.py world                                  Show world model
  python main.py questions                              Show open questions
  python main.py questions --all                        Include resolved questions
  python main.py resolve                                Interactive question resolution
  python main.py resolve 3 "Uses OAuth2"                Directly resolve question #3
  python main.py resolve 5 --dismiss                    Dismiss question #5
  python main.py resolve 3 --reopen                     Reopen question #3
  python main.py note "The auth module uses OAuth2"     Add a manual note
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # --- init ---
    subparsers.add_parser("init", help="Initialize/reset the brain schema")

    # --- ingest ---
    p_ingest = subparsers.add_parser("ingest", help="Ingest files or directories")
    p_ingest.add_argument("paths", nargs="+", help="File or directory paths to ingest")
    p_ingest.add_argument(
        "--transcript", "-t", action="store_true",
        help="Treat files as conversational transcripts"
    )
    p_ingest.add_argument(
        "--speaker-pattern", "-sp", default=None,
        help="Regex pattern for speaker turns in transcripts"
    )
    p_ingest.add_argument(
        "--tags", nargs="*", default=None,
        help="Tags to attach to ingested fragments"
    )
    p_ingest.add_argument(
        "--chunk-size", type=int, default=1500,
        help="Fragment chunk size in characters (default: 1500)"
    )

    # --- run (specific agents) ---
    p_run = subparsers.add_parser("run", help="Run specific agents in order")
    p_run.add_argument(
        "agents", nargs="+", choices=VALID_AGENTS,
        help=f"Agents to run: {', '.join(VALID_AGENTS)}"
    )
    p_run.add_argument("--focus", "-f", default=None, help="Focus area for agents")
    p_run.add_argument(
        "--batch-size", "-b", type=int, default=20,
        help="Number of fragments per batch (default: 20)"
    )

    # --- discover (all agents) ---
    p_discover = subparsers.add_parser("discover", help="Run a full discovery pass (all agents)")
    p_discover.add_argument("--focus", "-f", default=None, help="Focus area")
    p_discover.add_argument(
        "--skip", nargs="*", choices=VALID_AGENTS, default=[],
        help="Agents to skip"
    )
    p_discover.add_argument(
        "--batch-size", "-b", type=int, default=20,
        help="Number of fragments per batch (default: 20)"
    )

    # --- synthesise ---
    subparsers.add_parser("synthesise", help="Update the world model")
    subparsers.add_parser("synthesize", help="Update the world model")  # US spelling

    # --- status ---
    subparsers.add_parser("status", help="Show brain status report")

    # --- readiness ---
    subparsers.add_parser("readiness", help="Check readiness to crystallise")

    # --- world ---
    subparsers.add_parser("world", help="Show current world model")

    # --- questions ---
    p_questions = subparsers.add_parser("questions", help="Show open questions")
    p_questions.add_argument(
        "--priority", "-p", choices=["critical", "high", "medium", "low"],
        default=None, help="Filter by priority"
    )
    p_questions.add_argument(
        "--all", "-a", action="store_true", dest="show_all",
        help="Include resolved/dismissed questions"
    )

    # --- resolve ---
    p_resolve = subparsers.add_parser("resolve", help="Resolve an open question")
    p_resolve.add_argument(
        "question_number", nargs="?", type=int, default=None,
        help="Question number (from 'questions' listing). Omit for interactive mode."
    )
    p_resolve.add_argument(
        "answer", nargs="?", default=None,
        help="Answer text. Omit for interactive mode."
    )
    p_resolve.add_argument(
        "--dismiss", "-d", action="store_true",
        help="Dismiss the question (won't answer) instead of resolving"
    )
    p_resolve.add_argument(
        "--reopen", "-r", action="store_true",
        help="Reopen a previously resolved question"
    )

    # --- note ---
    p_note = subparsers.add_parser("note", help="Add a manual note/observation")
    p_note.add_argument("content", help="Note content")
    p_note.add_argument("--ref", default="manual", help="Source reference")
    p_note.add_argument("--tags", nargs="*", default=None, help="Tags")

    return parser


# ============================================================================
# COMMAND HANDLERS
# ============================================================================

async def cmd_init(orchestrator: BrainOrchestrator, args):
    await orchestrator.initialize()
    print("âœ… Brain schema initialized.")


async def cmd_ingest(orchestrator: BrainOrchestrator, args):
    total = 0
    for path_str in args.paths:
        path = Path(path_str)
        if not path.exists():
            print(f"  âŒ Path not found: {path_str}")
            continue

        if args.transcript:
            fragments = ingest_transcript(
                str(path),
                speaker_pattern=args.speaker_pattern,
                chunk_size=args.chunk_size,
                tags=args.tags,
            )
        elif path.is_dir():
            fragments = ingest_directory(
                str(path),
                chunk_size=args.chunk_size,
                tags=args.tags,
            )
        else:
            fragments = ingest_file(
                str(path),
                chunk_size=args.chunk_size,
                tags=args.tags,
            )

        ids = await orchestrator.ingest_fragments(fragments)
        print(f"  âœ… Ingested {len(ids)} fragments from {path_str}")
        total += len(ids)

    print(f"\n  ðŸ“¦ Total: {total} fragments ingested.")


async def cmd_run(orchestrator: BrainOrchestrator, args):
    """Run specific agents in the order provided."""
    print(f"  ðŸ”„ Running agents: {', '.join(args.agents)}")
    if args.focus:
        print(f"  ðŸŽ¯ Focus: {args.focus}")
    print()

    for agent_name in args.agents:
        archetype = AgentArchetype(agent_name)
        print(f"  â”€â”€ {archetype.value} â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
        result = await orchestrator.run_agent(
            archetype,
            focus_area=args.focus,
            batch_size=args.batch_size,
        )
        stats = result.get("stats", {})
        # Filter to non-zero stats for cleaner output
        non_zero = {k: v for k, v in stats.items() if v > 0}
        print(f"  âœ… {archetype.value}: {non_zero or 'no new findings'}")

        # Print summary/narrative if available
        output = result.get("output")
        if output:
            if hasattr(output, "summary") and output.summary:
                print(f"  ðŸ“ {output.summary[:300]}")
            elif hasattr(output, "narrative") and output.narrative:
                print(f"  ðŸ“ {output.narrative[:300]}")
            if hasattr(output, "questions") and output.questions:
                print(f"  â“ {len(output.questions)} new questions raised")
        print()

    print("  âœ… All agents complete.")


async def cmd_discover(orchestrator: BrainOrchestrator, args):
    agents = [a for a in AgentArchetype if a.value not in (args.skip or [])]

    print(f"  ðŸ”„ Full discovery pass: {', '.join(a.value for a in agents)}")
    if args.focus:
        print(f"  ðŸŽ¯ Focus: {args.focus}")
    print()

    results = await orchestrator.run_discovery_pass(
        focus_area=args.focus,
        agents=agents,
        batch_size=args.batch_size,
    )

    for agent_name, result in results.items():
        stats = result.get("stats", {})
        non_zero = {k: v for k, v in stats.items() if v > 0}
        print(f"    {agent_name}: {non_zero or 'no new findings'}")

    print("\n  âœ… Discovery pass complete.")


async def cmd_synthesise(orchestrator: BrainOrchestrator, args):
    print("  ðŸ”„ Running synthesiser...")
    output = await orchestrator.synthesise()
    if output:
        print(f"\n  ðŸŒ World Model (maturity: {output.maturity.value})")
        print(f"  Confidence: {output.overall_confidence:.0%}")
        print(f"\n{output.narrative}\n")
        if output.key_insights:
            print("  ðŸ’¡ Key Insights:")
            for i in output.key_insights:
                print(f"    - {i}")
        if output.key_concerns:
            print("\n  âš ï¸  Key Concerns:")
            for c in output.key_concerns:
                print(f"    - {c}")
        if output.recommendations:
            print("\n  ðŸŽ¯ Recommendations:")
            for r in output.recommendations:
                print(f"    - {r}")


async def cmd_status(orchestrator: BrainOrchestrator, args):
    report = await orchestrator.status_report()
    stats = report["graph_stats"]
    health = report["health"]
    wm = report["world_model"]

    print("\n  ðŸ“Š BRAIN STATUS")
    print(f"  â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
    print(f"  Fragments:      {stats.get('fragments', 0)}")
    print(f"  Entities:       {stats.get('entities', 0)}")
    print(f"  Process steps:  {stats.get('process_steps', 0)}")
    print(f"  Pain points:    {stats.get('pain_points', 0)}")
    print(f"  Temporal layers: {stats.get('temporal_layers', 0)}")
    print(f"  â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
    print(f"  Open questions:      {health.get('open_questions', 0)}")
    print(f"  Critical questions:  {health.get('critical_questions', 0)}")
    print(f"  Low-conf entities:   {health.get('low_confidence_entities', 0)}")
    print(f"  Orphan fragments:    {health.get('orphan_fragments', 0)}")
    print(f"  â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
    print(f"  World model:  v{wm.get('version', 0)} ({wm.get('maturity', 'none')})")
    conf_dist = stats.get("confidence_distribution")
    if conf_dist:
        print(f"  Confidence:   mean={conf_dist.get('mean_confidence', 0):.2f}  "
              f"min={conf_dist.get('min_confidence', 0):.2f}  "
              f"max={conf_dist.get('max_confidence', 0):.2f}")

    prios = report["investigation_priorities"]
    if prios.get("low_confidence_entities"):
        print("\n  âš ï¸  Investigate (low confidence):")
        for e in prios["low_confidence_entities"]:
            print(f"    - {e['name']} ({e['confidence']:.2f})")
    if prios.get("critical_questions"):
        print("\n  â“ Critical questions:")
        for q in prios["critical_questions"]:
            print(f"    - {q}")


async def cmd_readiness(orchestrator: BrainOrchestrator, args):
    check = await orchestrator.readiness_check()
    dims = check["dimensions"]

    print(f"\n  ðŸŽ¯ READINESS: {check['overall_readiness']:.0%}")
    print(f"  â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
    print(f"  Coverage:      {dims['coverage']:.0%}  {'â–ˆ' * int(dims['coverage'] * 20)}{'â–‘' * (20 - int(dims['coverage'] * 20))}")
    print(f"  Confidence:    {dims['confidence']:.0%}  {'â–ˆ' * int(dims['confidence'] * 20)}{'â–‘' * (20 - int(dims['confidence'] * 20))}")
    print(f"  Clarity:       {dims['clarity']:.0%}  {'â–ˆ' * int(dims['clarity'] * 20)}{'â–‘' * (20 - int(dims['clarity'] * 20))}")
    print(f"  Completeness:  {dims['completeness']:.0%}  {'â–ˆ' * int(dims['completeness'] * 20)}{'â–‘' * (20 - int(dims['completeness'] * 20))}")
    print(f"  â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€")
    print(f"  ðŸ“‹ {check['recommendation']}")
    blockers = check["blockers"]
    if blockers.get("open_contradictions"):
        print(f"  âš ï¸  {blockers['open_contradictions']} open contradictions")
    if blockers.get("critical_questions"):
        print(f"  â“ {blockers['critical_questions']} open questions")


async def cmd_world(db: BrainDB, args):
    world = await db.get_current_world_model()
    if world:
        print(f"\n  ðŸŒ World Model v{world.get('version')} "
              f"(maturity: {world.get('maturity')})")
        print(f"  Confidence: {world.get('overall_confidence', 0):.0%}")
        print(f"\n{world.get('narrative', 'No narrative yet.')}")
    else:
        print("  No world model yet. Run 'synthesise' first.")


async def cmd_questions(db: BrainDB, args):
    include_resolved = getattr(args, "show_all", False)
    questions = await db.get_questions_numbered(
        priority=getattr(args, "priority", None),
        include_resolved=include_resolved,
    )
    if questions:
        open_count = sum(1 for q in questions if q.get("status") == "open")
        total = len(questions)
        label = f"{total} questions ({open_count} open)" if include_resolved else f"{open_count} open questions"
        print(f"\n  â“ {label}:")
        for q in questions:
            idx = q["_index"]
            status = q.get("status", "?")
            priority = q.get("priority", "?")
            text = q.get("text", "")
            raised_by = q.get("raised_by", "?")
            category = q.get("category", "?")

            # Status indicator
            if status == "open":
                marker = "â—‹"
            elif status == "answered":
                marker = "âœ“"
            elif status == "wont_answer":
                marker = "âœ—"
            else:
                marker = "?"

            print(f"    {marker} #{idx:>3}  [{priority}] {text}")
            print(f"           Category: {category} | Raised by: {raised_by} | Status: {status}")
            if status == "answered" and q.get("answer"):
                print(f"           Answer: {q['answer'][:200]}")
    else:
        print("  No questions found.")


async def cmd_resolve(db: BrainDB, args):
    """Resolve, dismiss, or reopen a question."""
    # Get all questions (including resolved if reopening)
    include_resolved = getattr(args, "reopen", False)
    questions = await db.get_questions_numbered(include_resolved=include_resolved)

    if not questions:
        print("  No questions found.")
        return

    # If no question number provided, go interactive
    q_num = args.question_number
    if q_num is None:
        # Show questions first
        for q in questions:
            idx = q["_index"]
            status = q.get("status", "?")
            priority = q.get("priority", "?")
            marker = "â—‹" if status == "open" else ("âœ“" if status == "answered" else "âœ—")
            print(f"    {marker} #{idx:>3}  [{priority}] {q.get('text', '')}")

        print()
        try:
            q_num = int(input("  Question number: ").strip())
        except (ValueError, KeyboardInterrupt):
            print("  Cancelled.")
            return

    # Find the question by index
    question = next((q for q in questions if q["_index"] == q_num), None)
    if not question:
        print(f"  âŒ Question #{q_num} not found. Valid range: 1-{len(questions)}")
        return

    q_id = question["id"]
    print(f"\n  ðŸ“‹ Question #{q_num}: {question.get('text', '')}")
    print(f"     Priority: {question.get('priority')} | Category: {question.get('category')}")
    print(f"     Status: {question.get('status')} | Raised by: {question.get('raised_by')}")

    # Handle reopen
    if args.reopen:
        if question.get("status") == "open":
            print("  â„¹ï¸  Question is already open.")
            return
        success = await db.reopen_question(q_id)
        if success:
            print("  âœ… Question reopened.")
        else:
            print("  âŒ Failed to reopen question.")
        return

    # Handle dismiss
    if args.dismiss:
        reason = args.answer or input("  Reason for dismissing (optional): ").strip()
        success = await db.dismiss_question(q_id, reason)
        if success:
            print("  âœ… Question dismissed.")
        else:
            print("  âŒ Failed to dismiss question.")
        return

    # Handle resolve
    answer = args.answer
    if not answer:
        print()
        answer = input("  Answer: ").strip()
        if not answer:
            print("  Cancelled (no answer provided).")
            return

    success = await db.resolve_question(q_id, answer, resolved_by="manual")
    if success:
        print(f"  âœ… Question #{q_num} resolved.")
    else:
        print(f"  âŒ Failed to resolve question #{q_num}.")


async def cmd_note(orchestrator: BrainOrchestrator, args):
    fragment = create_manual_note(
        args.content,
        source_ref=args.ref,
        tags=args.tags,
    )
    ids = await orchestrator.ingest_fragments([fragment])
    print(f"  âœ… Note stored as fragment {ids[0]}")


# ============================================================================
# INTERACTIVE MODE
# ============================================================================

async def interactive_mode(db: BrainDB, orchestrator: BrainOrchestrator):
    """Original interactive CLI loop."""
    print("Connected to SurrealDB. Type 'help' for commands.\n")

    while True:
        print("\n--- COMMANDS ---")
        print("  init         â€” Initialize/reset the brain schema")
        print("  ingest       â€” Ingest files or directories")
        print("  transcript   â€” Ingest a conversational transcript")
        print("  note         â€” Add a manual note/observation")
        print("  discover     â€” Run a full discovery pass (all agents)")
        print("  agent        â€” Run a single agent")
        print("  synthesise   â€” Update the world model")
        print("  status       â€” Show brain status report")
        print("  readiness    â€” Check readiness to crystallise")
        print("  world        â€” Show current world model")
        print("  questions    â€” Show open questions")
        print("  resolve      â€” Resolve/dismiss/reopen a question")
        print("  quit         â€” Exit")
        print()

        cmd = input("ðŸ§  > ").strip().lower()

        try:
            if cmd == "init":
                await orchestrator.initialize()
                print("âœ… Brain schema initialized.")

            elif cmd == "ingest":
                path = input("  Path (file or directory): ").strip()
                if Path(path).is_dir():
                    fragments = ingest_directory(path)
                elif Path(path).is_file():
                    fragments = ingest_file(path)
                else:
                    print(f"  âŒ Path not found: {path}")
                    continue
                ids = await orchestrator.ingest_fragments(fragments)
                print(f"  âœ… Ingested {len(ids)} fragments from {path}")

            elif cmd == "transcript":
                path = input("  Transcript file path: ").strip()
                pattern = input("  Speaker pattern (regex, or blank for auto): ").strip()
                fragments = ingest_transcript(
                    path, speaker_pattern=pattern or None,
                )
                ids = await orchestrator.ingest_fragments(fragments)
                print(f"  âœ… Ingested {len(ids)} transcript fragments")

            elif cmd == "note":
                content = input("  Note content: ").strip()
                ref = input("  Source reference (optional): ").strip() or "manual"
                fragment = create_manual_note(content, source_ref=ref)
                ids = await orchestrator.ingest_fragments([fragment])
                print(f"  âœ… Note stored as fragment {ids[0]}")

            elif cmd == "discover":
                focus = input("  Focus area (optional, press Enter to skip): ").strip()
                print("  ðŸ”„ Running full discovery pass...")
                results = await orchestrator.run_discovery_pass(
                    focus_area=focus or None,
                )
                for agent_name, result in results.items():
                    stats = result.get("stats", {})
                    print(f"    {agent_name}: {stats}")
                print("  âœ… Discovery pass complete.")

            elif cmd == "agent":
                print("  Available agents:")
                for a in AgentArchetype:
                    print(f"    - {a.value}")
                name = input("  Agent name: ").strip().lower()
                try:
                    archetype = AgentArchetype(name)
                except ValueError:
                    print(f"  âŒ Unknown agent: {name}")
                    continue
                focus = input("  Focus area (optional): ").strip()
                print(f"  ðŸ”„ Running {archetype.value}...")
                result = await orchestrator.run_agent(
                    archetype, focus_area=focus or None,
                )
                stats = result.get("stats", {})
                print(f"  âœ… {archetype.value} complete: {stats}")
                output = result.get("output")
                if hasattr(output, "summary"):
                    print(f"\n  ðŸ“ Summary: {output.summary}")
                elif hasattr(output, "narrative"):
                    print(f"\n  ðŸ“ Narrative: {output.narrative[:500]}...")

            elif cmd == "synthesise":
                print("  ðŸ”„ Running synthesiser...")
                output = await orchestrator.synthesise()
                if output:
                    print(f"\n  ðŸŒ World Model (maturity: {output.maturity.value}):")
                    print(f"  {output.narrative[:800]}...")
                    if output.key_insights:
                        print("\n  ðŸ’¡ Key Insights:")
                        for i in output.key_insights:
                            print(f"    - {i}")
                    if output.recommendations:
                        print("\n  ðŸŽ¯ Recommendations:")
                        for r in output.recommendations:
                            print(f"    - {r}")

            elif cmd == "status":
                report = await orchestrator.status_report()
                print("\n  ðŸ“Š BRAIN STATUS:")
                print(f"  Graph: {json.dumps(report['graph_stats'], indent=4)}")
                print(f"  World Model: {json.dumps(report['world_model'], indent=4)}")
                print(f"  Health: {json.dumps(report['health'], indent=4)}")
                if report["investigation_priorities"]["low_confidence_entities"]:
                    print("\n  âš ï¸  Low confidence entities:")
                    for e in report["investigation_priorities"]["low_confidence_entities"]:
                        print(f"    - {e['name']} ({e['confidence']:.2f})")
                if report["investigation_priorities"]["critical_questions"]:
                    print("\n  â“ Critical questions:")
                    for q in report["investigation_priorities"]["critical_questions"]:
                        print(f"    - {q}")

            elif cmd == "readiness":
                check = await orchestrator.readiness_check()
                print(f"\n  ðŸŽ¯ READINESS: {check['overall_readiness']:.0%}")
                print(f"  Coverage:     {check['dimensions']['coverage']:.0%}")
                print(f"  Confidence:   {check['dimensions']['confidence']:.0%}")
                print(f"  Clarity:      {check['dimensions']['clarity']:.0%}")
                print(f"  Completeness: {check['dimensions']['completeness']:.0%}")
                print(f"\n  ðŸ“‹ {check['recommendation']}")
                if check["blockers"]["open_contradictions"]:
                    print(f"  âš ï¸  {check['blockers']['open_contradictions']} open contradictions")

            elif cmd == "world":
                world = await db.get_current_world_model()
                if world:
                    print(f"\n  ðŸŒ World Model v{world.get('version')} "
                          f"(maturity: {world.get('maturity')})")
                    print(f"  Confidence: {world.get('overall_confidence', 0):.0%}")
                    print(f"\n{world.get('narrative', 'No narrative yet.')}")
                else:
                    print("  No world model yet. Run 'synthesise' first.")

            elif cmd == "questions":
                questions = await db.get_questions_numbered()
                if questions:
                    print(f"\n  â“ {len(questions)} open questions:")
                    for q in questions:
                        idx = q["_index"]
                        priority = q.get("priority", "?")
                        print(f"    â—‹ #{idx:>3}  [{priority}] {q.get('text', '')}")
                        print(f"           Category: {q.get('category', '?')} | "
                              f"Raised by: {q.get('raised_by', '?')}")
                else:
                    print("  No open questions.")

            elif cmd == "resolve":
                questions = await db.get_questions_numbered()
                if not questions:
                    print("  No open questions.")
                    continue
                print(f"\n  â“ {len(questions)} open questions:")
                for q in questions:
                    idx = q["_index"]
                    priority = q.get("priority", "?")
                    print(f"    â—‹ #{idx:>3}  [{priority}] {q.get('text', '')}")
                print()
                try:
                    q_num = int(input("  Question number: ").strip())
                except (ValueError, KeyboardInterrupt):
                    print("  Cancelled.")
                    continue
                question = next((q for q in questions if q["_index"] == q_num), None)
                if not question:
                    print(f"  âŒ Question #{q_num} not found.")
                    continue
                print(f"\n  ðŸ“‹ {question.get('text', '')}")
                action = input("  Action â€” (r)esolve, (d)ismiss, (s)kip: ").strip().lower()
                if action in ("r", "resolve"):
                    answer = input("  Answer: ").strip()
                    if answer:
                        await db.resolve_question(question["id"], answer, "manual")
                        print(f"  âœ… Question #{q_num} resolved.")
                    else:
                        print("  Cancelled.")
                elif action in ("d", "dismiss"):
                    reason = input("  Reason (optional): ").strip()
                    await db.dismiss_question(question["id"], reason)
                    print(f"  âœ… Question #{q_num} dismissed.")
                else:
                    print("  Skipped.")

            elif cmd in ("quit", "exit", "q"):
                print("\n  ðŸ‘‹ Brain shutting down.")
                await db.close()
                break

            elif cmd == "help":
                continue

            else:
                print(f"  âŒ Unknown command: {cmd}")

        except KeyboardInterrupt:
            print("\n  (interrupted)")
        except Exception as e:
            logger.error(f"Error: {e}", exc_info=True)
            print(f"  âŒ Error: {e}")


# ============================================================================
# MAIN ENTRY POINT
# ============================================================================

async def run():
    print(BANNER)

    parser = build_parser()
    args = parser.parse_args()

    # Connect to SurrealDB
    db = BrainDB()
    await db.connect()
    orchestrator = BrainOrchestrator(db)

    try:
        if args.command is None:
            # No command = interactive mode
            await interactive_mode(db, orchestrator)

        elif args.command == "init":
            await cmd_init(orchestrator, args)

        elif args.command == "ingest":
            await cmd_ingest(orchestrator, args)

        elif args.command == "run":
            await cmd_run(orchestrator, args)

        elif args.command == "discover":
            await cmd_discover(orchestrator, args)

        elif args.command in ("synthesise", "synthesize"):
            await cmd_synthesise(orchestrator, args)

        elif args.command == "status":
            await cmd_status(orchestrator, args)

        elif args.command == "readiness":
            await cmd_readiness(orchestrator, args)

        elif args.command == "world":
            await cmd_world(db, args)

        elif args.command == "questions":
            await cmd_questions(db, args)

        elif args.command == "resolve":
            await cmd_resolve(db, args)

        elif args.command == "note":
            await cmd_note(orchestrator, args)

    finally:
        await db.close()


if __name__ == "__main__":
    asyncio.run(run())
