"""Where can we fit the most pain variants into one million bases?"""
from _data import variants

def window(v):
    return [w.id for w in variants if w.chrom == v.chrom and 0 <= w.pos - v.pos < 1_000_000]

start = max(variants, key=lambda v: len(window(v)))
print(start.chrom, "from", start.pos, "→", *window(start))
