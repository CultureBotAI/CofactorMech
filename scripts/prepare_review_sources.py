"""Retrieve exact historical inputs needed by the governed review checker."""
from pathlib import Path

from check_review_event_base import verify_commit
from record_review import load_document, read_bytes, review_paths


def prepare(root: Path) -> None:
    verified = set()
    for path in review_paths(root):
        review = load_document(read_bytes(root, path))
        revision = review["source"]["git_revision"]
        if revision not in verified:
            verify_commit(root, revision, fetch=True)
            verified.add(revision)


if __name__ == "__main__":
    prepare(Path.cwd().resolve())
