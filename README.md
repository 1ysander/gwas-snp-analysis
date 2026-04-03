# GWAS SNP Enrichment Analysis

A computational pipeline that maps pain-associated GWAS variants to cell-type-specific regulatory elements, identifying which cell types are most enriched for pain-related genetic signals.

## Overview

```
     GWAS Catalog (pain SNPs)
              │
     ┌────────┴────────┐
     │  SNP Mapping &   │
     │  Density Profiling│
     └────────┬────────┘
              │
   ┌──────────┴──────────┐
   │                     │
   ▼                     ▼
Layer 1: Global        Layer 2: Focused
Overlap (all SNPs      Overlap (enriched
× all cell types)      chromosome, ±500bp)
   │                     │
   └──────────┬──────────┘
              ▼
     Cell-type Ranking
```

**Layer 1** — tests all 107 pain-associated SNPs against 222 cell-type cCRE peak sets to identify which cell types harbor the most GWAS hits in their regulatory regions.

**Layer 2** — zooms into the most SNP-dense chromosome and applies a ±500bp window around each cCRE to capture proximal regulatory effects, ranking cell types by focused enrichment.

## Data

### SNP Data
- **File:** `data/pain_snps_clean.csv`
- **Source:** [GWAS Catalog — EFO_0010100](https://www.ebi.ac.uk/gwas/efotraits/EFO_0010100)
- 107 SNP associations for pain-related traits (rsIDs, chromosomal positions, p-values)

### Cell-Type Peak Data
- **Files:** `data/peaks/*.bed` (222 cell-type BED files)
- **Source:** [CATlas Human Enhancer Atlas — cCREs](https://catlas.org/humanenhancer/data/cCREs/)
- Candidate cis-regulatory elements (cCREs) per cell type from single-cell ATAC-seq

## What the Pipeline Does

1. **Loads SNPs** from the GWAS catalog CSV and normalizes chromosome names
2. **Computes per-chromosome SNP density** (SNPs / chromosome length in bp, hg38)
3. **Identifies enriched chromosomes** — those above average density, with fold-change
4. **Layer 1 overlap** — intersects all SNPs with each cell type's cCRE peaks, ranks by hit count
5. **Layer 2 overlap** — focuses on the most enriched chromosome with a ±500bp window for higher sensitivity

## Usage

```bash
python main.py
```

No dependencies beyond Python 3 standard library.

## Example Output

```
loaded 107 SNPs across 22 chromosomes
avg density: 3.52e-08

enriched chromosomes:
  chr1   1.73x
  chr3   2.18x
  ...

most enriched: chr3 at 2.18x

-- layer 1: global overlap (107 SNPs) --
top 10:
  1. Astrocyte_1  12
  2. Microglia    11
  ...

-- layer 2: chr3 overlap (9 SNPs, 500bp window) --
  1. Oligodendrocyte  3
  2. Astrocyte_1      2
  ...
```

## Project Structure

```
gwas-snp-analysis/
├── main.py                    # Analysis pipeline
├── data/
│   ├── pain_snps_clean.csv    # GWAS pain SNP associations
│   └── peaks/                 # 222 cell-type cCRE BED files
│       ├── Astrocyte_1.bed
│       ├── Microglia.bed
│       └── ...
└── README.md
```
