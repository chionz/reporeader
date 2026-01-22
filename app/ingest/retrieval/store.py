import json
from pathlib import Path

def store_chunks(repo_path: Path, chunks):
    with open(repo_path.parent / "repo_chunks.json", "w") as f:
            json.dump(chunks, f, indent=2)

    return {
          "json_filepath": f"{repo_path.parent}/repo_chunks.json"
    }