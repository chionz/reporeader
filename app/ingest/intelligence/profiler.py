from pathlib import Path
from app.ingest.intelligence.models import RepoProfile
from app.ingest.intelligence.detector import detect_languages
from app.ingest.intelligence.extractors import detect_frameworks, detect_entry_points

def profile_repo(repo_path: Path) -> RepoProfile:
    return RepoProfile(
        languages=detect_languages(repo_path),
        frameworks=detect_frameworks(repo_path),
        entry_points=detect_entry_points(repo_path),
        tooling=[],
        has_docker=(repo_path / "Dockerfile").exists(),
        has_ci=(repo_path / ".github/workflows").exists(),
        readme_path="README.md" if (repo_path / "README.md").exists() else None,
    )
