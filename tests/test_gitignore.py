import os
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_local_artifacts_are_ignored_inside_skills():
    paths = {
        "skills/example/__pycache__/",
        "skills/example/module.pyc",
        "skills/example/.pytest_cache/v/cache/nodeids",
        "skills/example/node_modules/package/index.js",
        "skills/example/.DS_Store",
        "skills/example/._SKILL.md",
        "skills/example/Thumbs.db",
        "skills/example/desktop.ini",
    }
    ignored = subprocess.check_output(
        ["git", "-c", f"core.excludesFile={os.devnull}", "check-ignore", "--no-index", *sorted(paths)],
        cwd=ROOT,
        text=True,
    )
    assert set(ignored.splitlines()) == paths
