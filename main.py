# GWAS SNP Analysis Tool
# this tool looks at pain SNPs and compares them to cell type peak data

import csv
import os
import glob

# chromosome lengths in base pairs (hg38)
chrom_lengths = {
    "chr1": 248956422, "chr2": 242193529, "chr3": 198295559,
    "chr4": 190214555, "chr5": 181538259, "chr6": 170805979,
    "chr7": 159345973, "chr8": 145138636, "chr9": 138394717,
    "chr10": 133797422, "chr11": 135086622, "chr12": 133275309,
    "chr13": 114364328, "chr14": 107043718, "chr15": 101991189,
    "chr16": 90338345, "chr17": 83257441, "chr18": 80373285,
    "chr19": 58617616, "chr20": 64444167, "chr21": 46709983,
    "chr22": 50818468,
}


def load_snps(filepath):
    """Load SNPs from csv and return a list of dicts and a counts dict."""
    snps = []
    counts = {}
    file = open(filepath, "r")
    reader = csv.DictReader(file)
    for row in reader:
        chrom = row["chromosome"]
        if not chrom.startswith("chr"):
            chrom = "chr" + chrom
        snps.append({
            "rsid": row["rsid"],
            "chrom": chrom,
            "pos": int(row["position"])
        })
        # count how many snps per chromosome
        if chrom in counts:
            counts[chrom] = counts[chrom] + 1
        else:
            counts[chrom] = 1
    file.close()
    return snps, counts


def get_density(counts, chrom_lengths):
    """Calculate SNP density per chromosome."""
    density = {}
    for chrom in counts:
        density[chrom] = counts[chrom] / chrom_lengths[chrom]
    return density


def find_enriched(density):
    """Find chromosomes above average density and return them with fold change."""
    avg = sum(density.values()) / len(density)
    enriched = {}
    for chrom in density:
        fold = density[chrom] / avg
        if fold > 1:
            enriched[chrom] = round(fold, 2)
    return enriched, avg


def read_bed(filepath):
    """Read a BED file and return a list of tuples."""
    regions = []
    file = open(filepath, "r")
    for line in file:
        # skip header lines
        if line.startswith("#") or line.startswith("track") or line.startswith("browser"):
            continue
        parts = line.strip().split("\t")
        if len(parts) < 3:
            continue
        chrom = parts[0]
        if not chrom.startswith("chr"):
            chrom = "chr" + chrom
        try:
            start = int(parts[1])
            end = int(parts[2])
        except ValueError:
            continue
        regions.append((chrom, start, end))
    file.close()
    return regions


def count_overlaps(snp_list, regions, window=0):
    """Count how many SNPs fall inside (or near) a set of regions."""
    # sort regions by chromosome so we dont check everything every time
    by_chrom = {}
    for chrom, start, end in regions:
        if chrom not in by_chrom:
            by_chrom[chrom] = []
        by_chrom[chrom].append((start, end))

    hit = 0
    for snp in snp_list:
        for start, end in by_chrom.get(snp["chrom"], []):
            if (start - window) <= snp["pos"] < (end + window):
                hit = hit + 1
                break
    return hit


# ok lets actually run the thing

print("GWAS SNP Analysis Tool")
print()

snps, counts = load_snps("data/pain_snps_clean.csv")
density = get_density(counts, chrom_lengths)
enriched, avg = find_enriched(density)

print(f"loaded {len(snps)} SNPs across {len(counts)} chromosomes")
print(f"avg density: {avg:.2e}")
print()

print("enriched chromosomes:")
for chrom in enriched:
    print(f"  {chrom}  {enriched[chrom]}x")

# find the top one
top_chrom = None
top_fold = 0
for chrom in enriched:
    if enriched[chrom] > top_fold:
        top_chrom = chrom
        top_fold = enriched[chrom]

print(f"\nmost enriched: {top_chrom} at {top_fold}x")

# now do the cell type stuff
bed_files = glob.glob(os.path.join("data/peaks", "*.bed"))
print(f"\nfound {len(bed_files)} cell type BED files")

if len(bed_files) > 0:

    # layer 1: all snps vs all cell types
    print(f"\n-- layer 1: global overlap ({len(snps)} SNPs) --")
    results = {}
    for bed_path in bed_files:
        name = os.path.splitext(os.path.basename(bed_path))[0]
        regions = read_bed(bed_path)
        results[name] = count_overlaps(snps, regions)

    # sort by overlap count
    ranked = sorted(results.items(), key=lambda x: x[1], reverse=True)

    print("\ntop 10:")
    for i in range(10):
        name = ranked[i][0]
        n = ranked[i][1]
        print(f"  {i + 1}. {name}  {n}")

    print("\nbottom 10:")
    bottom = ranked[len(ranked) - 10:]
    for i in range(len(bottom)):
        name = bottom[i][0]
        n = bottom[i][1]
        print(f"  {i + 1}. {name}  {n}")

    # layer 2: zoom into the most enriched chromosome
    # use a 500bp window because the cCRE peaks are narrow
    focus_snps = []
    for snp in snps:
        if snp["chrom"] == top_chrom:
            focus_snps.append(snp)

    print(f"\n-- layer 2: {top_chrom} overlap ({len(focus_snps)} SNPs, 500bp window) --")

    focus_results = {}
    for bed_path in bed_files:
        name = os.path.splitext(os.path.basename(bed_path))[0]
        regions = read_bed(bed_path)
        # only keep regions on our chromosome
        filtered = []
        for chrom, start, end in regions:
            if chrom == top_chrom:
                filtered.append((chrom, start, end))
        focus_results[name] = count_overlaps(focus_snps, filtered, window=500)

    ranked_focus = sorted(focus_results.items(), key=lambda x: x[1], reverse=True)

    printed_any = False
    for i in range(len(ranked_focus)):
        name = ranked_focus[i][0]
        n = ranked_focus[i][1]
        if n > 0:
            print(f"  {i + 1}. {name}  {n}")
            printed_any = True

    if not printed_any:
        print("  no overlaps found")

print("\ndone")
