"""Which gene annotations keep coming up across different variants?"""
from collections import Counter
from _data import variants

names = Counter(g.strip() for v in variants for g in v.gene.split(","))
for gene, count in names.most_common(5):
    if count > 1 and gene:
        print(gene, "appears on", count, "rows")
