"""Check tracked content and ZIP members without reporting sensitive values."""

import re
import subprocess
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

# Allow the generic sandbox account and the calendar API's relative endpoint.
# A slash within a URL (for example after the host name) is not a home root.
HOME_PATH = re.compile(
    rb"(?:[a-z]:[\\/]+users[\\/]+"
    rb"|(?<![\w.])/(?:home/(?!claude/)|users/(?!me/)))"
    rb"(?!(?:<local path>|<name>|<username>)(?=[\\/\s]|$))"
    rb"[^\s/\\]",
    re.IGNORECASE,
)


def contains_private_path(data):
    # Include UTF-16 text and escaped Windows separators.
    return HOME_PATH.search(data.replace(b"\x00", b"")) is not None


class PrivatePathRegression(unittest.TestCase):
    def test_tracked_files_and_zip_members_have_no_private_paths(self):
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
            self.fail(f"The private path was found in {files} tracked files and {members} ZIP members")


if __name__ == "__main__":
    unittest.main()
