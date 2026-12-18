# Chronic pain, 107 variants

I took 107 genetic variants linked to chronic pain from the [GWAS Catalog](https://www.ebi.ac.uk/gwas/efotraits/EFO_0010100) and checked where they land across 222 maps of regulatory DNA from [CATlas](https://catlas.org/humanenhancer/data/cCREs/).

There are [16 little experiments](experiments/). Start here → [What happens if you count near misses?](experiments/07_zoom_out.py)

```text
Distance to the nearest region     Variants out of 107

Direct hit     ████                          14
≤ 100 bases    ██████                        25
≤ 500 bases    ████████████                  47
≤ 1,000 bases  ██████████████████            70
≤ 5,000 bases  ██████████████████████████   103
```

One variant [missed by just 3 bases](experiments/13_near_misses.py). These counts assume both datasets use the same genome build. I haven't verified that yet.

## How main.py works

```text
                  107 variants
                       │
           ┌───────────┴───────────┐
           ▼                       ▼
    All chromosomes       Chromosome with the
                          most variants per base
           │                       │
    Direct overlaps       Allow 500 bases either side
           │                       │
           └───────────┬───────────┘
                       ▼
            Rank cell maps by hits
```

## Run it

Python 3, no extra packages. Pick any command from the repo root.

```bash
python3 experiments/07_zoom_out.py
python3 experiments/run_all.py
python3 main.py
```

```text
gwas-snp-analysis/
├── main.py
├── experiments/
│   ├── 01_photo_finish.py
│   ├── …
│   ├── 16_farthest_out.py
│   └── run_all.py
└── data/
    ├── pain_snps_clean.csv
    └── peaks/
```
