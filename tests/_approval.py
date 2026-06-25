import os
from pathlib import Path

GOLDEN_DIR = Path(__file__).parent / "golden"


def assert_matches_golden(golden_id: str, actual: str) -> None:
    """Compare actual serialized output to tests/golden/{id}.approved.txt."""
    path = GOLDEN_DIR / f"{golden_id}.approved.txt"
    if os.environ.get("UPDATE_GOLDEN") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(actual, encoding="utf-8")
        return
    expected = path.read_text(encoding="utf-8")
    assert actual == expected, (
        f"golden mismatch: {golden_id}\n"
        f"--- expected ---\n{expected}\n"
        f"--- actual ---\n{actual}"
    )


def serialize_int6(values: list[int]) -> str:
    """PRD §8.1 — int[6] 1-index: r1,c1,n1,r2,c2,n2 comma-separated."""
    return ",".join(str(v) for v in values)
