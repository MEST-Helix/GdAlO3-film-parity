# Magnetic-Plane Parity and Altermagnetic Spin Splitting in GdAlO₃ Films

**Xiang Yang Kong** · School of Materials Science and Engineering, Shanghai Jiao Tong University, Shanghai, 200240, China

**Wei Ren** · Physics Department, Materials Genome Institute, International Centre for Quantum and Molecular Structures, Shanghai University, Shanghai, 200444, China

**[Read the full paper on GitHub](GdAlO3.md)** · [Open PDF directly](https://mest-helix.github.io/GdAlO3-film-parity/GdAlO3.pdf) · [Five-page reader](https://mest-helix.github.io/GdAlO3-film-parity/paper.html) · [Research website](https://mest-helix.github.io/GdAlO3-film-parity/)

If `GdAlO3.pdf` opens a blank preview, select **[GdAlO3.md](GdAlO3.md)** in the file list. It contains the full text, equations, figures, and table without requiring GitHub’s PDF viewer.

[中文说明](README.zh-CN.md) · [Reproduction guide](REPRODUCING.md) · [23 calculations](cases.csv) · [Citation](CITATION.cff)

This repository accompanies the manuscript revised on 31 December 2026. [Figure 1](arxiv/analysis/Fig1.png) shows the orthorhombic GdAlO₃ structure and G-type order alongside the thickness and termination comparison for symmetric, neutral (001) films. It is a research snapshot, not a claim of publication.

## What changes with thickness?

For collinear G-type order without spin–orbit coupling, reversing a stack with an even number of Gd planes exchanges spin sublattices and protects spin degeneracy. An odd count permits a splitting. Relaxation changes its magnitude substantially.

| Chemical planes | Faces | Gd planes | Fixed S₈ (meV) | Relaxed S₈ (meV) |
|---:|---|---:|---:|---:|
| 5 | AlO₂ | 2 | 0.00240 | 0.00155 |
| 5 | GdO | 3 | 29.14 | 20.00 |
| 7 | AlO₂ | 3 | 77.84 | 0.790 |
| 7 | GdO | 4 | 0.02294 | 0.00096 |

All entries above use the **SCF** eigenvalues at (¼,¼,0). S₈ is the RMS of eight equal-rank spin differences, not a single-band splitting. In the **fixed-potential** mirror tests below, gray bars in (a) and (d) show numerical residuals of PT-protected degeneracy on the same ±8 μeV scale. Blue and orange bars in (b) and (c) show sign reversals on separate meV scales. The upper bar of each pair is the reference momentum, the lower its mirror.

<img src="arxiv/analysis/Fig2.png" alt="Mirror-related spin differences for four relaxed slabs, in meV for odd Gd counts and microelectronvolts for even counts" width="510">

Parallel alignment is lower in all four relaxed films. The [seven-plane comparisons](stage7/table1-seven.csv) give −52.28 meV/Gd (AlO₂) and −60.31 meV/Gd (GdO) relative to G-type order. The strongest relaxed splitting requires G-type order in the five-plane GdO film (0.732 nm between outer Gd planes). A denser self-consistent mesh is still needed to assess the small relaxed seven-plane signal.

## Quick start

Use an extracted copy or clone. No QE installation or pseudopotentials are needed for the analysis.

```sh
python3 reproduce.py
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py --figures
python check_parity.py
```

The first command uses the standard library only. The figure command re-extracts numerical tables from archived outputs in a temporary directory and writes figures and manuscript source to `build/`. The parity test independently enumerates 30 ideal slabs. See [REPRODUCING.md](REPRODUCING.md) for software versions, exclusions and optional QE runs.

## Files

- [Manuscript source](arxiv/source/GdAlO3.tex), four vector figures and [metadata](arxiv/metadata.txt).
- [Figure data and analysis](arxiv/analysis): [SCF and probe comparison](arxiv/analysis/stack.csv), [mirror pairs](arxiv/analysis/mirror.csv), [layer spectra](arxiv/analysis/layers.csv), [oxygen displacement](arxiv/analysis/oxygen.csv), [energy comparison](arxiv/analysis/energies.csv).
- [SCF decks](inputs) and [pseudopotential checksums](pseudo/SHA256SUMS).
- [Reference slab](stage2/Al3), [domain reversal](stage3/reverse), [termination series](stage5), [seven-plane results](stage5/seven/resume), [controls and projections](stage6) and [seven-plane parallel states](stage7).

## Citation and permissions

Please cite the manuscript and identify the revision used. See [CITATION.cff](CITATION.cff). No open license is granted in this snapshot. Contact the authors for permissions beyond applicable law. The external software, structure records and pseudopotentials have their own terms.
