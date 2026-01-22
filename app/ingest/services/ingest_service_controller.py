import json
from pathlib import Path
from app.ingest.services.cloner import clone_repo
from app.ingest.services.tree import walk_repo
from app.ingest.services.filters import should_ignore, should_include
from app.ingest.services.reader import read_file
from app.ingest.services.writer import write_digest
from app.ingest.intelligence.profiler import profile_repo
from app.ingest.retrieval.chunker import chunk_repo
from app.ingest.retrieval.store import store_chunks


def ingest_repo(repo_url: str) -> Path:
    """ Service function to clone repo read through it and append all content into a txt file"""
    
    # Clone and return file path
    repo_path = clone_repo(repo_url)
    profile = profile_repo(repo_path)

    collected = []

    for file_path in walk_repo(repo_path):
        if should_ignore(file_path):
            continue
        if not should_include(file_path):
            continue

        content = read_file(file_path)
        if not content:
            continue

        rel_path = file_path.relative_to(repo_path)
        collected.append((rel_path, content))

    collected_files = [
        {"file_path": str(rel_path), "content": content} for rel_path, content in collected
    ]

    chunks = chunk_repo(collected_files)

    make_chunks = store_chunks(repo_path, chunks)

    output_path = repo_path.parent / "repo_ingest.txt"
    write_digest(repo_path, collected, output_path)

    return output_path, profile, make_chunks
