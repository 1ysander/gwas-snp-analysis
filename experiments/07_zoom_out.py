"""How much does the answer change if we count near misses?"""
from _data import overlaps

for bases in [0, 100, 500, 1000, 5000, 10000]:
    seen = set().union(*overlaps(bases).values())
    print("Within", bases, "bases →", len(seen), "unique variants")
