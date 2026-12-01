from collections import Counter
from math import prod

from common import run


def day_1(inp: str) -> int:
    data = inp.splitlines()
    print(f"{len(data)} lines in data")

    c = Counter(data)
    counts = [(v, k) for k, v in c.items()]
    counts.sort()
    print(counts[:3])

    return prod(int(k) for _, k in counts[:3])


if __name__ == "__main__":
    run(day_1)