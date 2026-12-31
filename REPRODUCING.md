# Evidence and reproduction

Use the repository root as the working directory. The scripts were tested with CPython 3.13.18; exact top-level packages are in requirements.txt. Do not disable assertions. No background simulation is launched.

## Analysis from archived output

1. `python reproduce.py` checks SHA256SUMS, case records, atom labels and the relaxed coordinates used in the new decks. Checksums describe the distributed snapshot; deliberate edits require a new manifest.
2. `python reproduce.py --figures` runs the checks, then executes the analysis in temporary copies. It compares numeric CSV fields (absolute tolerance 1e-7, relative tolerance 1e-8) and regenerates the four vector figures. The individual analysis scripts are lower-level tools that may overwrite CSV files; use the wrapper.
3. `python check_parity.py` extends the two seven-plane bulk truncations by four-plane repeats and compares the enumerated operations at odd thicknesses 3–31 with stage6/parity.csv. This is not an energy calculation.
4. Optional: run `tectonic build/GdAlO3.tex` to compile the rebuilt figures with REVTeX 4.2. To compile the supplied vector originals instead, use the five files in arxiv/source. Tectonic may download TeX packages on first use.

| Evidence | Data and method |
|---|---|
| Fig. 1 | For panels (a,b), crystal.py reads bulk-G.in (MAGNDATA 0.410, Pbnm) and checks all six Gd neighbors within 4.15 Å per bulk site. Panel (b) shows the eight Gd sites nearest Al at (1/2,0,1/2), not a single magnetic cell. The script checks zero spin sum in each plane and antiparallel alignment on all 12 displayed links. This tests the input order, not its stability. Panels (c,d) show five chemical planes. For (e), stack_data.py reads scf.xml and accepted.xml; stack.py draws only SCF rows. The reference rank is the electron count divided by two. |
| Fig. 2 | mirror.py uses the four relaxed potentials. Ranks are sorted per spin, not tracked by orbital character. k is fractional in plane. mirror.csv uses meV; panels (a) and (d) display numerical residuals in μeV. |
| Fig. 2(d) sensitivity | check_pt.py compares the original star-david quartet with the pair-10 mirror pair for Gd7 at fixed potential. pt_check.csv reports μeV. This separate check is not included in the original seven probe points in cases.csv. A trial at 1e-12 Ry reported an unconverged eigenvalue and is excluded. |
| Fig. 3 | projections.py reads proj.out, atomic_proj.xml and SCF energies for both five-plane reference films. The plotted window is ±0.5 eV with 50 meV Gaussian broadening. |
| Fig. 4 | audit.py checks the oxygen displacements. plot.py uses the tight one-face calculation. The two-face solution is not compensated. |
| Table I | audit.py reads the five- and seven-plane energies. R_G_meV_Gd is the G-state relaxation gain (fixed minus relaxed, per Gd), listed on relaxed rows. dF_meV_Gd is parallel minus G at the indicated geometry protocol. All four films have both fixed and independently relaxed parallel references. G_cation_span_nm is the distance between the mean heights of the two outer cation planes for the relaxed G state. The three additional seven-plane runs are in stage7/. |

stage2/Al3 and stage3/reverse are fixed three-plane SCF domain checks. stage5/Al7-check contains extra probes on the fixed Al7-G geometry, the parallel comparison and the denser fixed-geometry SCF. These separate probes are not counted in the Al7-G case row. The GdO-terminated seven-plane case is Gd7; Al7 denotes AlO₂ termination. The final G-type five-plane records are under stage5/continuation, and seven-plane records under stage5/seven/resume. Earlier restart segments are not included.

## Optional independent SCF calculations

The recorded jobs used [Quantum ESPRESSO](https://www.quantum-espresso.org/) 7.6 and Gd 4f U = 6 eV. The experimental reference is [MAGNDATA 0.410](https://www.cryst.ehu.eus/magndata/index.php?this_label=0.410). Read the publication and respect the original terms.

Obtain the three PAW UPF files from [SSSP PBE Efficiency 1.3.0](https://sssp.materialscloud.org/) according to [the release manifest](https://raw.githubusercontent.com/materialscloud-org/discover-sssp-react/refs/heads/main/data/v1.3.0/SSSP_1.3.0_PBE_efficiency.json). Place them in pseudo/ using the names in pseudo/SHA256SUMS. Example for macOS, with QE on PATH:

```sh
(cd pseudo && shasum -a 256 -c SHA256SUMS)
mkdir -p work/stage5/seven/resume/Al7-G-relax
pw.x -in inputs/stage5/seven/resume/Al7-G-relax/scf.in > work/Al7-scf.out
```

Use a fresh work directory for each run and check the hashes before launching. QE runs can be computationally expensive. The 23 portable decks use atomic initialization; for a relaxed case the positions come from the final SCF XML in bohr. They are **single-point** inputs, not exact restart files. The archived stage directories retain the original settings and outputs with machine-specific paths made relative. Some pw.in, bands.in and proj.in records require a prior charge density or wave functions and are not standalone. Do not run the archived inputs in place.

The release omits scratch files, binary densities, wave functions, restart history, external executables and third-party UPFs. The supplied symmetry residuals are recorded results, not recalculated by the ideal-slab test. The QE logs retain IEEE flags. Check electronic and ionic convergence, magnetic signs, and sampling dependence independently before interpreting sub-meV differences. New SCF runs may converge to a different branch.
