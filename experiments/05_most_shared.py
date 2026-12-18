"""Which pain variants land in regulatory regions across the most cell maps?"""
from collections import Counter
from _data import overlaps

counts = Counter(key for hits in overlaps().values() for key in hits)
for key, n in counts.most_common(5):
    print(key, "appears in", n, "maps")
