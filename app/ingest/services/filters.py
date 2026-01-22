IGNORE_DIRS = {
    ".git", ".venv", "venv", "node_modules",
    "__pycache__", "dist", "build", ".idea", ".vscode",
    ".git", "__pycache__", ".venv", "venv", "node_modules", 
    ".mypy_cache", ".pytest_cache",
}

IGNORE_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif",
    ".zip", ".exe", ".pdf", ".woff", ".ttf",
    ".pyc", ".pyo", ".pyd"
}

ALLOWED_EXTENSIONS = {
    ".py", ".js", ".ts", ".go",
    ".md", ".txt", ".json",
    ".yaml", ".yml", ".toml"
}

SPECIAL_FILES = {
    "Dockerfile", "Makefile", ".env.example"
}

def should_ignore(path):
    for part in path.parts:
        if part.startswith(".") and part not in SPECIAL_FILES:
            return True
        if part in IGNORE_DIRS:
            return True
    return False

def should_include(path):
    if path.name in SPECIAL_FILES:
        return True
    return path.suffix in ALLOWED_EXTENSIONS
