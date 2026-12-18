"""How often do ten random variants get as few direct hits as the top ten?"""
from random import Random
from _data import variants, overlaps

seen = set().union(*overlaps().values())
def hits(group):
    return sum(v.id in seen for v in group)

rng = Random(42)
top = hits(sorted(variants, key=lambda v: v.p)[:10])
draws = [hits(rng.sample(variants, 10)) for _ in range(1000)]
print(top, "of 10 hit. Random groups had that few or fewer", sum(n <= top for n in draws), "times out of 1000")
