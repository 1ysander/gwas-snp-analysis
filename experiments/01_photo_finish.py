"""How close are the two closest pain variants?"""
from _data import variants

ordered = sorted(variants, key=lambda v: (v.chrom, v.pos))
pairs = zip(ordered, ordered[1:])
gap, a, b = min((b.pos - a.pos, a, b) for a, b in pairs if a.chrom == b.chrom)
print(a.id, "and", b.id, "are", gap, "bases apart on", a.chrom)
