from pathlib import Path

COMMON_ENTRY_FILES = [
    "main.py",
    "app.py",
    "server.py",
    "index.js",
    "src/main.ts",
]

def detect_frameworks(repo_path: Path) -> list[str]:
    frameworks = set()

    if (repo_path / "pyproject.toml").exists():
        frameworks.add("Python")

    if (repo_path / "requirements.txt").exists():
        frameworks.add("Python")

    if (repo_path / "package.json").exists():
        content = (repo_path / "package.json").read_text(errors="ignore")
        if "react" in content:
            frameworks.add("React")
        if "next" in content:
            frameworks.add("Next.js")

    if (repo_path / "Dockerfile").exists():
        frameworks.add("Dockerized")

    return list(frameworks)


def detect_entry_points(repo_path: Path) -> list[str]:
    found = []
    for entry in COMMON_ENTRY_FILES:
        path = repo_path / entry
        if path.exists():
            found.append(entry)
    return found
