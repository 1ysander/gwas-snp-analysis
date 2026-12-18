"""Which variant is farthest from any mapped regulatory region?"""
from _data import variants, maps

rows = maps().values()
def distance(v):
    return min(row[v.id] for row in rows if v.id in row)

outlier = max(variants, key=distance)
print(outlier.id, "→", distance(outlier), "bases to the nearest region")
