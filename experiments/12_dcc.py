"""DCC appears 12 times. Are those variants scattered or clustered?"""
from _data import variants, overlaps

positions = [v.pos for v in variants if v.gene == "DCC"]
seen = set().union(*overlaps().values())
print("DCC span:", max(positions) - min(positions), "bases")
print("Direct hits:", sum(v.id in seen for v in variants if v.gene == "DCC"))
