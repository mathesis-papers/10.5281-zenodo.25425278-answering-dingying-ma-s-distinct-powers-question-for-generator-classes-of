"""Check the cyclic matchings in Proposition 4 using the printed entries."""
from pathlib import Path
from itertools import combinations_with_replacement
import re

tex = Path(__file__).with_name("note.tex").read_text(encoding="utf-8")


def check(d, left, right, values):
    if sorted(values) != right or len(left) != len(values):
        raise ValueError("Wrong matched set")
    outputs = [(a + b) % d for a, b in zip(left, values)]
    if len(set(outputs)) != len(left):
        raise ValueError("Repeated sum")
    print(f"mod {d}   {left} + {values} -> {outputs}")


for k, d in [(4, 5), (5, 5), (6, 7)]:
    entries = list(range(d-k, d))
    check(d, entries, entries, entries)

witness = re.search(r"Pair \$1,2,3,4,5\$ with \$([1-5,]+)\$", tex)
entries = list(range(1, 6))
check(6, entries, entries, list(map(int, witness[1].split(","))))


def S(i):
    return sorted(set(range(8)) - {0, i})


rows = re.findall(r"^([1-4])&([&1-7]+)$", tex.replace("\\\\\n", "\n"), re.M)
if [row[0] for row in rows] != list("1234"):
    raise ValueError("Expected four matching rows")
for i, j in combinations_with_replacement(range(1, 5), 2):
    digits = rows[i-1][1].split("&")[j-1]
    check(8, S(i), S(j), list(map(int, digits)))

