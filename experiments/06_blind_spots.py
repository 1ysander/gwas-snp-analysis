"""How many variants miss every single map?"""
from _data import variants, overlaps

seen = set().union(*overlaps().values())
print(len(variants) - len(seen), "of", len(variants), "have no direct overlap")
