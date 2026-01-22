from pathlib import Path

def write_digest(repo_path: Path, files: list, output_path: Path):
    with open(output_path, "w", encoding="utf-8") as out:
        out.write("=" * 50 + "\n")
        out.write(f"REPOSITORY INGEST\n")
        out.write(f"PATH: {repo_path}\n")
        out.write("=" * 50 + "\n\n")

        for rel_path, content in files:
            out.write(f"\n--- FILE: {rel_path} ---\n")
            out.write(content)
            out.write("\n")
