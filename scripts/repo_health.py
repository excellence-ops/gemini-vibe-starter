#!/usr/bin/env python3
import os
import sys
import json
from pathlib import Path

CORE_FILES = [
    Path(".github/workflows/gemini-agent.yml"),
    Path(".aider.conf.yml"),
    Path("AI_GUARDRAILS.md"),
    Path("README.md")
]

IGNORED_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules", ".aider.tags.cache.v1", ".aider.tags.cache.v4", ".venv"}

def scan_repo():
    repo_root = Path(__file__).resolve().parent.parent
    extension_counts = {}
    missing_files = []
    total_files = []

    # Count extensions and total files
    for root, dirs, files in os.walk(repo_root):
        # Modify dirs in-place to skip ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        
        root_path = Path(root)
        if any(ignored in root_path.parts for ignored in IGNORED_DIRS):
            continue

        for file in files:
            total_files.append(file)
            file_path = root_path / file
            ext = file_path.suffix.lower() if file_path.suffix else "no_extension"
            extension_counts[ext] = extension_counts.get(ext, 0) + 1

    # Check core files
    for core_file in CORE_FILES:
        full_path = repo_root / core_file
        if not full_path.is_file():
            missing_files.append(str(core_file))

    all_present = len(missing_files) == 0

    summary = {
        "status": "ok" if all_present else "failed",
        "total_files": len(total_files),
        "extensions": dict(sorted(extension_counts.items())),
        "core_files_present": all_present,
        "missing_files": missing_files
    }

    print(json.dumps(summary, indent=2))

    if not all_present:
        sys.exit(1)
    else:
        sys.exit(0)

def main():
    """Scan the repository and output its health summary."""
    scan_repo()

if __name__ == "__main__":
    main()
