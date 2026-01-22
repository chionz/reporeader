from collections import Counter
from pathlib import Path

EXTENSION_LANGUAGE_MAP = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".go": "Go",
    ".rs": "Rust",
    ".php": "PHP",
}

def detect_languages(repo_path: Path) -> dict[str, float]:
    counter = Counter()

    for path in repo_path.rglob("*"):
        if not path.is_file():
            continue
        ext = path.suffix
        if ext in EXTENSION_LANGUAGE_MAP:
            counter[EXTENSION_LANGUAGE_MAP[ext]] += 1

    total = sum(counter.values()) or 1
    return {lang: round(count / total, 2) for lang, count in counter.items()}
