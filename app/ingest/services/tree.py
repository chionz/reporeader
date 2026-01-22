from pathlib import Path

def walk_repo(repo_path: Path):
    """
    Yield all files in the repo.
    """
    for path in repo_path.rglob("*"):
        if path.is_file():
            yield path
