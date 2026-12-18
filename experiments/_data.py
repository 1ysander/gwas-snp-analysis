"""Shared inputs. Cache each variant's distance to the nearest region in each map."""
import csv
import json
from bisect import bisect_left
from pathlib import Path
from typing import NamedTuple

root = Path(__file__).resolve().parents[1] / "data"
source = root / "pain_snps_clean.csv"

class Variant(NamedTuple):
    id: str
    chrom: str
    pos: int
    p: float
    gene: str

with source.open() as f:
    variants = [Variant(r["rsid"], r["chromosome"], int(r["position"]),
                        float(r["pvalue"]), r["gene"]) for r in csv.DictReader(f)]

def distances(path):
    starts, ends = {}, {}
    with path.open() as f:
        for line in f:
            chrom, a, b = line.split()[:3]
            starts.setdefault(chrom, []).append(int(a))
            ends.setdefault(chrom, []).append(int(b))
    for values in [*starts.values(), *ends.values()]:
        values.sort()
    result = {}
    for v in variants:
        if v.chrom not in starts:
            continue
        a, b = starts[v.chrom], ends[v.chrom]
        x = v.pos - 1  # GWAS is one-based, BED is zero-based and end-exclusive.
        i = bisect_left(a, x + 1)
        j = bisect_left(b, x + 1)
        if i > j:
            result[v.id] = 0
        else:
            gaps = []
            if j:
                gaps.append(x - (b[j-1] - 1))
            if i < len(a):
                gaps.append(a[i] - x)
            result[v.id] = min(gaps)
    return result

def maps():
    paths = sorted((root / "peaks").glob("*.bed"))
    cache = Path(__file__).parent / "__pycache__" / "distances.json"
    stamp = [[p.name, p.stat().st_mtime_ns, p.stat().st_size] for p in [source, Path(__file__), *paths]]
    if cache.exists():
        previous, data = json.loads(cache.read_text())
        if previous == stamp:
            return data
    print("Reading cell maps for the first time…", flush=True)
    data = {p.stem: distances(p) for p in paths}
    cache.parent.mkdir(exist_ok=True)
    cache.write_text(json.dumps([stamp, data]))
    return data

def overlaps(radius=0):
    return {name: {key for key, gap in row.items() if gap <= radius}
            for name, row in maps().items()}
