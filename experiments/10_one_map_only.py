"""Which variants show up in just one cell map?"""
from _data import overlaps

locations = {}
for name, hits in overlaps().items():
    for key in hits:
        locations.setdefault(key, []).append(name)
for key, names in sorted(locations.items()):
    if len(names) == 1:
        print(key, "→", names[0])
