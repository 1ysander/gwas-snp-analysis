"""If we drop the three most shared variants, how many matches disappear?"""
from collections import Counter
from _data import overlaps

counts = Counter(key for hits in overlaps().values() for key in hits)
lost = sum(n for key, n in counts.most_common(3))
print(lost, "of", sum(counts.values()), "variant–map matches disappear")
