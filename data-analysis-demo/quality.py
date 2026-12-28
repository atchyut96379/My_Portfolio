"""Run with Python 3. Synthetic amounts are integer cents."""
from collections import Counter


def audit(rows):
    seen = set()
    counts = Counter()
    for key, amount in rows:
        counts["input"] += 1
        if key in seen:
            counts["duplicate"] += 1
        elif amount <= 0:
            counts["invalid"] += 1
        else:
            seen.add(key)
            counts["accepted"] += 1
            counts["cents"] += amount
    return counts


if __name__ == "__main__":
    rows = ((i, 100 if i % 100 else -1) for i in range(100_000))
    result = audit(rows)
    assert result == {"input": 100000, "accepted": 99000, "invalid": 1000, "cents": 9900000}
    assert audit([(1, 100), (1, 100)])["duplicate"] == 1
    print(dict(result))
