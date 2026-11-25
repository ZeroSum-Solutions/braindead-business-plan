"""Subprocess worker for the concurrent-writer test: appends N rows to one table, then exits.

Usage: python _worker.py <engine-root> <table> <worker-name> <count> [shared-key-prefix]
With a shared-key-prefix every worker uses the same idempotency keys, so each key must land once.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from _lib.data import Store  # noqa: E402


def main() -> int:
    root, table, name, count = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    shared = sys.argv[5] if len(sys.argv) > 5 else None
    st = Store(root)
    for i in range(count):
        row = {
            "platform": "youtube", "handle": f"{name}-{i}", "url": f"https://example.test/{name}/{i}",
            "added_by": name, "status": "proposed", "source_url": f"https://example.test/{name}/{i}",
            "rights_note": "test row; no third-party material",
            "data": {"pad": "x" * 3000, "worker": name, "i": i},      # long rows make a torn write likely
        }
        st.append(table, row, idempotency_key=f"{shared}-{i}" if shared else None)
    return 0


if __name__ == "__main__":
    sys.exit(main())
