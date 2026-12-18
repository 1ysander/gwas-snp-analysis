"""How many associations survive if we make the p-value cutoff stricter?"""
from _data import variants

for cutoff in [5e-8, 1e-9, 1e-10, 1e-11, 1e-12]:
    print("p ≤", cutoff, "→", sum(v.p <= cutoff for v in variants), "variants")
