import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_internal_notes_are_not_tracked():
    internal = {
        "SESSION-MEMORY-FOR-CLAUDE.md",
        "OVERNIGHT-E2E-TEST-REPORT.md",
        "T26-REPORT.md",
        "RESTART-REPORT-20261224.md",
        "SESSION-LOG.md",
        "state.json",
    }
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True)
    assert not internal.intersection(tracked.split("\0"))
