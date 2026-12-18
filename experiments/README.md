# Tiny experiments in chronic pain genetics

Run `python3 experiments/run_all.py` from the project root, or try just one with `python3 experiments/07_zoom_out.py`. The first run that uses cell maps builds a local cache.

Start with **07**. Change the distance in bases and watch how many of the 107 variants count as hits. **13** shows which variants were just outside. **09** and **15** ask how much of the pattern survives when you remove the busiest variants.

Each numbered file starts with its question. Shared file reading and distance calculations live in `_data.py`. A direct hit means a variant falls inside a BED interval. Multiple intervals in one map count once per variant.

These are exploratory counts. They assume the GWAS and BED files use the same genome build, which hasn't been verified. Neuron maps are identified by filename. Nearby variants can be correlated, and different maps can share regions. The shuffle samples only from these 107 variants.
