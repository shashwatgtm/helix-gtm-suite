import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LOCKFILE = ROOT / "skills/competitive-intelligence-market-research/package-lock.json"


def test_hono_includes_lambda_host_fix():
    """GHSA-fchq-xxfc-3c5m affects Hono versions before 4.13.26."""
    packages = json.loads(LOCKFILE.read_text(encoding="utf-8"))["packages"]
    for path, package in packages.items():
        if path.endswith("node_modules/hono"):
            version = tuple(map(int, package["version"].split(".")))
            assert version >= (4, 13, 26), path
