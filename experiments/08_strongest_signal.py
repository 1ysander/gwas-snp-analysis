"""Does the smallest p-value also give us a direct regulatory hit?"""
from _data import variants, maps

best = min(variants, key=lambda v: v.p)
gap, name = min((row[best.id], name) for name, row in maps().items() if best.id in row)
print(best.id, "p =", best.p, "→ nearest region is", gap, "bases away in", name)
