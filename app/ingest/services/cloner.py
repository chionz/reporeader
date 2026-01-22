from pathlib import Path
import subprocess
import uuid

BASE_TEMP_DIR = Path("temp")

def clone_repo(repo_url: str) -> Path:
    """
    Clone a GitHub repo into a project-local temp directory.
    """
    BASE_TEMP_DIR.mkdir(exist_ok=True)

    repo_id = f"repo_{uuid.uuid4().hex[:8]}"
    repo_root = BASE_TEMP_DIR / repo_id
    repo_path = repo_root / "repo"

    repo_root.mkdir(parents=True, exist_ok=True)

    result = subprocess.run(
        ["git", "clone", "--depth", "1", repo_url, str(repo_path)],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"Git clone failed: {result.stderr}")

    return repo_path
