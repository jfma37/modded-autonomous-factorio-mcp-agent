"""Where a measured number came from: the blueprint's digest, the commit of the code and the game's mods."""
import hashlib, subprocess


def blueprint_digest(path) -> str:
    """SHA-256 of a blueprint string file (surrounding whitespace ignored, as the import scripts read it)."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read().strip()).hexdigest()


def git_commit(root):
    """Short hash of HEAD, with "-dirty" when tracked files differ from it; None without git."""
    def git(*args):
        return subprocess.run(("git", "-C", str(root)) + args, capture_output=True, text=True, check=True, timeout=30).stdout.strip()
    try:
        head = git("rev-parse", "--short", "HEAD")
        return head + ("-dirty" if git("status", "--porcelain", "--untracked-files=no") else "")
    except (OSError, subprocess.SubprocessError):
        return None
