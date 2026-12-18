"""How many cell maps go completely blank when we remove one variant?"""
from collections import Counter
from _data import overlaps

alone = Counter(next(iter(hits)) for hits in overlaps().values() if len(hits) == 1)
key, n = alone.most_common(1)[0]
print("Removing", key, "leaves", n, "more maps without hits")
