"""Which five variants came closest without hitting any map?"""
from _data import variants, maps

rows = maps().values()
nearest = {v.id: min(r[v.id] for r in rows if v.id in r) for v in variants}
misses = sorted((gap, key) for key, gap in nearest.items() if gap > 0)
for gap, key in misses[:5]:
    print(key, "missed by", gap, "bases")
