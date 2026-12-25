import re
import subprocess
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# Match absolute paths, including escaped Windows separators. The calendar
# example and the proposal builder use generic Mac and sandbox accounts.
PRIVATE_PATH = re.compile(
    rb"[a-z]:[\\/]+users[\\/]+"
    rb"|f:[\\/]+helix[-]work\b"
    rb"|(?<![\w.])/(?:users/(?!me/)|home/(?!claude/)|root/)[^\s/]",
    re.IGNORECASE,
)


def contains_private_path(data):
    # Also cover UTF-16 text without requiring a single encoding for the repo.
    return PRIVATE_PATH.search(data.replace(b"\x00", b"")) is not None


def test_tracked_files_and_zip_members_have_no_private_paths():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    files = members = 0
    for name in tracked.split(b"\0"):
        if not name:
            continue
        path = ROOT / name.decode("utf-8")
        if contains_private_path(name) or contains_private_path(path.read_bytes()):
            files += 1
        if path.suffix.lower() == ".zip":
            with zipfile.ZipFile(path) as archive:
                for entry in archive.infolist():
                    if contains_private_path(entry.filename.encode()) or contains_private_path(
                        archive.read(entry)
                    ):
                        members += 1

    if files or members:
        raise AssertionError(f"[private path] in {files} tracked files and {members} ZIP members")
