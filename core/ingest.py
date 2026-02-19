"""
Fragment ingestion utilities.

Handles chunking and preparing raw source materials into
Fragment objects ready for the brain. Supports various
input formats: text files, markdown, code, transcripts, etc.
"""

from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

from core.models import Fragment, SourceType


# ============================================================================
# TEXT CHUNKING
# ============================================================================

def chunk_text(
    text: str,
    chunk_size: int = 1500,
    overlap: int = 200,
    separator: str = "\n\n",
) -> list[str]:
    """
    Split text into overlapping chunks.

    Tries to split on paragraph boundaries first,
    falls back to sentence boundaries, then hard splits.
    """
    # First try splitting on the separator (paragraphs)
    paragraphs = text.split(separator)
    chunks = []
    current_chunk = ""

    for para in paragraphs:
        if len(current_chunk) + len(para) + len(separator) <= chunk_size:
            current_chunk += (separator if current_chunk else "") + para
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            # If a single paragraph exceeds chunk_size, split on sentences
            if len(para) > chunk_size:
                sentences = re.split(r'(?<=[.!?])\s+', para)
                current_chunk = ""
                for sent in sentences:
                    if len(current_chunk) + len(sent) + 1 <= chunk_size:
                        current_chunk += (" " if current_chunk else "") + sent
                    else:
                        if current_chunk:
                            chunks.append(current_chunk.strip())
                        current_chunk = sent
            else:
                current_chunk = para

    if current_chunk.strip():
        chunks.append(current_chunk.strip())

    # Add overlap by prepending the tail of the previous chunk
    if overlap > 0 and len(chunks) > 1:
        overlapped = [chunks[0]]
        for i in range(1, len(chunks)):
            prev_tail = chunks[i - 1][-overlap:]
            overlapped.append(prev_tail + "\n..." + chunks[i])
        chunks = overlapped

    return chunks


# ============================================================================
# SOURCE TYPE DETECTION
# ============================================================================

def detect_source_type(filepath: str) -> SourceType:
    """Detect the source type based on file extension and content."""
    ext = Path(filepath).suffix.lower()

    extension_map = {
        ".md": SourceType.DOCUMENTATION,
        ".txt": SourceType.DOCUMENTATION,
        ".rst": SourceType.DOCUMENTATION,
        ".pdf": SourceType.DOCUMENTATION,
        ".doc": SourceType.DOCUMENTATION,
        ".docx": SourceType.DOCUMENTATION,
        ".py": SourceType.CODE,
        ".js": SourceType.CODE,
        ".ts": SourceType.CODE,
        ".cs": SourceType.CODE,
        ".java": SourceType.CODE,
        ".go": SourceType.CODE,
        ".rs": SourceType.CODE,
        ".rb": SourceType.CODE,
        ".php": SourceType.CODE,
        ".sql": SourceType.SCHEMA,
        ".surql": SourceType.SCHEMA,
        ".prisma": SourceType.SCHEMA,
        ".json": SourceType.CONFIG,
        ".yaml": SourceType.CONFIG,
        ".yml": SourceType.CONFIG,
        ".toml": SourceType.CONFIG,
        ".env": SourceType.CONFIG,
        ".ini": SourceType.CONFIG,
        ".xml": SourceType.CONFIG,
        ".swagger": SourceType.API,
        ".openapi": SourceType.API,
    }

    return extension_map.get(ext, SourceType.OTHER)


# ============================================================================
# FILE INGESTION
# ============================================================================

def ingest_file(
    filepath: str,
    source_type: Optional[SourceType] = None,
    chunk_size: int = 1500,
    tags: Optional[list[str]] = None,
) -> list[Fragment]:
    """
    Read a file and produce chunked fragments.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    if source_type is None:
        source_type = detect_source_type(filepath)

    text = path.read_text(encoding="utf-8", errors="replace")
    chunks = chunk_text(text, chunk_size=chunk_size)

    fragments = []
    for i, chunk in enumerate(chunks):
        fragments.append(
            Fragment(
                source_type=source_type,
                source_ref=str(path.absolute()),
                content=chunk,
                chunk_index=i,
                tags=tags or [],
            )
        )

    return fragments


def ingest_directory(
    directory: str,
    extensions: Optional[list[str]] = None,
    chunk_size: int = 1500,
    tags: Optional[list[str]] = None,
    recursive: bool = True,
) -> list[Fragment]:
    """
    Recursively ingest all supported files from a directory.
    """
    dirpath = Path(directory)
    if not dirpath.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")

    # Default extensions
    if extensions is None:
        extensions = [
            ".md", ".txt", ".py", ".js", ".ts", ".sql", ".json",
            ".yaml", ".yml", ".cs", ".java", ".go", ".toml", ".xml",
            ".rst", ".surql",
        ]

    all_fragments = []
    pattern = "**/*" if recursive else "*"

    for path in sorted(dirpath.glob(pattern)):
        if path.is_file() and path.suffix.lower() in extensions:
            try:
                frags = ingest_file(
                    str(path),
                    chunk_size=chunk_size,
                    tags=(tags or []) + [path.parent.name],
                )
                all_fragments.extend(frags)
            except Exception as e:
                print(f"Warning: Failed to ingest {path}: {e}")

    return all_fragments


# ============================================================================
# TRANSCRIPT INGESTION
# ============================================================================

def ingest_transcript(
    filepath: str,
    speaker_pattern: Optional[str] = None,
    chunk_size: int = 2000,
    tags: Optional[list[str]] = None,
) -> list[Fragment]:
    """
    Ingest a conversational transcript.

    Tries to keep speaker turns together rather than splitting
    mid-sentence. Larger default chunk size than documents because
    conversational context needs more surrounding material.
    """
    path = Path(filepath)
    text = path.read_text(encoding="utf-8", errors="replace")

    # If a speaker pattern is provided, split on speaker turns
    if speaker_pattern:
        turns = re.split(speaker_pattern, text)
        # Recombine into chunks that respect speaker boundaries
        chunks = []
        current = ""
        for turn in turns:
            if len(current) + len(turn) <= chunk_size:
                current += "\n" + turn
            else:
                if current.strip():
                    chunks.append(current.strip())
                current = turn
        if current.strip():
            chunks.append(current.strip())
    else:
        chunks = chunk_text(text, chunk_size=chunk_size, overlap=300)

    return [
        Fragment(
            source_type=SourceType.TRANSCRIPT,
            source_ref=str(path.absolute()),
            content=chunk,
            chunk_index=i,
            tags=(tags or []) + ["transcript"],
        )
        for i, chunk in enumerate(chunks)
    ]


# ============================================================================
# MANUAL NOTE INGESTION
# ============================================================================

def create_manual_note(
    content: str,
    source_ref: str = "manual",
    tags: Optional[list[str]] = None,
) -> Fragment:
    """
    Create a fragment from a manual note or observation.

    Use this during exploration when you want to record something
    that didn't come from a document — an insight, a hypothesis,
    a question from a stakeholder conversation, etc.
    """
    return Fragment(
        source_type=SourceType.MANUAL_NOTE,
        source_ref=source_ref,
        content=content,
        tags=(tags or []) + ["manual"],
    )
