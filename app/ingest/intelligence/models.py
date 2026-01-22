from dataclasses import dataclass
from typing import List, Dict, Optional

@dataclass
class RepoProfile:
    languages: Dict[str, float]
    frameworks: List[str]
    entry_points: List[str]
    tooling: List[str]
    has_docker: bool
    has_ci: bool
    readme_path: Optional[str]
