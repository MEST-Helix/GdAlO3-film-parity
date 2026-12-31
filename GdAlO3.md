# Magnetic-Plane Parity and Altermagnetic Spin Splitting in GdAlO₃ Films

**[Open the PDF directly](https://mest-helix.github.io/GdAlO3-film-parity/GdAlO3.pdf)** · [Five-page reader](https://mest-helix.github.io/GdAlO3-film-parity/paper.html) · [LaTeX source](arxiv/source/GdAlO3.tex) · [Calculation data](cases.csv)

**Xiang Yang Kong** · School of Materials Science and Engineering, Shanghai Jiao Tong University, Shanghai, 200240, China · [xykong@sjtu.edu.cn](mailto:xykong@sjtu.edu.cn)

**Wei Ren** · Physics Department, Materials Genome Institute, International Centre for Quantum and Molecular Structures, Shanghai University, Shanghai, 200444, China · [renwei@shu.edu.cn](mailto:renwei@shu.edu.cn)

31 December 2026 · [Results table](#table-i) · [Conclusion](#conclusion) · [References](#references)

## Abstract

A GdAlO₃(001) film with five chemical planes and two GdO faces shows the strongest altermagnetic spin splitting among the four relaxed films we studied. For collinear G-type antiferromagnetic order without spin-orbit coupling, the root-mean-square splitting across eight levels at $`(1/4,1/4)`$ reaches 20.00 meV in this film (0.73 nm between outer Gd planes). A seven-plane film with AlO₂ faces (1.13 nm between outer Al planes) retains the same $`d_{xy}`$ sign reversal but yields only 0.790 meV. Both films contain three Gd planes. In the other two films, an even number of Gd planes enforces spin degeneracy through combined inversion and time reversal. Parallel alignment is lower in energy by 52–81 meV per Gd in all four films, making stabilization of G-type order essential for observing the predicted splitting.

## Introduction

A surface can distinguish the two spin sublattices of a compensated magnet even when the bulk bands are spin degenerate. In a film with two equivalent faces, the surface spin contrasts can cancel at every energy and momentum. Which films retain a measurable splitting when the ions relax?

Spin-group theory identifies the spatial operations that exchange spin sublattices in a collinear magnet [1, 2]. For a bulk altermagnet, the film orientation can change the symmetry of the projected spin splitting. In CrSb, for example, the bulk *g*-wave order yields a *d*-wave pattern in the (210) projection [3]. Spin-integrated soft-x-ray angle-resolved photoemission spectroscopy (ARPES) has resolved momentum-dependent band splitting in epitaxial CrSb films [4].

In contrast, bulk G-type GdAlO₃ has spin-degenerate bands. We hold the (001) orientation fixed and vary the termination and thickness. In the orthorhombic $`Pbnm`$ structure [5, 6], tilted $`\mathrm{AlO_6}`$ octahedra share corners [Fig. 1(a)]. In the collinear neutron model, each Gd moment is antiparallel to its six nearest Gd neighbors: four in its own GdO plane and one in each adjacent GdO plane. The two Gd moments per in-plane cell cancel within each plane, while the spin pattern reverses across each AlO₂ plane [Fig. 1(b)]. The parity of the Gd-plane count therefore determines whether the two surface spin contrasts add or cancel.

![Figure 1: Crystal and compensated G-type moments](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig1.png)

**[Figure 1](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig1.png).** From bulk G-type order to film parity in GdAlO₃. (a) Orthorhombic perovskite. (b) Eight Gd sites in two adjacent GdO planes. Each plane shows two moments along $`+a`$ (blue) and two along $`-a`$ (red) [6], giving zero net moment. Solid and dashed lines connect antiparallel neighbors within and between planes, respectively. Only relative spin signs enter the nonrelativistic model. (c),(d) Five-plane films. Signs label Gd spins, not plane moments. $`D_t`$ and $`D_b`$ are the top and bottom spin contrasts. (e) Self-consistent (SCF) $`S_8`$ [Eq. (5)] at $`\mathbf q_0=(1/4,1/4)`$ on the same shifted mesh. Shading indicates even (blue) or odd (orange) Gd-plane count *N*. Fixed denotes bulk-truncated coordinates.

## Plane reversal

Let *L* count alternating GdO and AlO₂ planes, grouping the rumpled oxygen sites with their parent plane. Identical terminations require odd *L*. There are two Gd sites of opposite spin in each of the *N* magnetic planes. For $`L\geq 3`$,

$$
N=\frac{L+\xi}{2},\qquad
\xi=\begin{cases}+1&\mathrm{GdO\ faces},\\-1&\mathrm{AlO_2\ faces}.\end{cases}\tag{1}
$$

The in-plane glide $`g=\{m_x|\tfrac12\,\tfrac12\,0\}`$ exchanges these sites within every GdO plane. We use spin labels independent of the spatial axes. An operation that exchanges them is understood to be accompanied by a spin flip.

There are only two ways to map the ordered planes of a finite slab onto themselves: preserve their sequence or reverse it. In the first case the chemical motif allows only the identity and *g*, modulo in-plane translations. To see why, consider one GdO plane. In fractional coordinates each species forms a pair $`(x,y)`$ and $`(1/2-x,y+1/2)`$. The Gd and O representatives are $`(0.483,0.46575)`$ and $`(0.5775,0.9875)`$, respectively. Neither pair admits a shorter translation. Reversing *y* would require different translations for Gd and O, with or without reversal of *x*. The orthorhombic metric rules out interchanging the axes.

For odd *N*, the central plane is GdO. Reflection $`m_z`$ through this plane reverses the stack and preserves the spin labels. For even *N*, the center lies in an AlO₂ plane. Inversion $`\mathcal P`$ through an Al site reverses the stack and exchanges opposite spins [Fig. 1(c),(d)]. Composing either reversal with *g* exhausts the remaining operations, since the product of any two reversals preserves the sequence. The decorated motif repeats after four chemical planes. Increasing *L* by four leaves the mapping $`j\mapsto L-1-j`$ unchanged modulo four, including the oxygen displacements. This extends the result to arbitrary symmetric truncations of that motif. A separate site enumeration using spglib [7] reproduced the operation sets for both terminations at every odd *L* from 3 through 31. These are structural checks, not total-energy calculations.

Write $`A_{\ell s}(\mathbf q,E)`$ for a spectral trace projected on plane $`\ell`$ and spin *s*, with in-plane momentum in reciprocal lattice units. Let $`D_\ell=A_{\ell\uparrow}-A_{\ell\downarrow}`$. Complex conjugation in each scalar spin block relates $`\mathbf q`$ to $`-\mathbf q`$. In the even case inversion followed by time reversal, PT, therefore relates opposite spins on opposite faces at the *same* momentum. In the odd case $`m_z`$ relates equal spins. Both statements reduce to

$$
\boxed{D_t(\mathbf q,E)=pD_b(\mathbf q,E),\quad p=(-1)^{N-1}.}\tag{2}
$$

Equation (2) applies to any two symmetry-related planes provided the self-consistent magnetic state retains the corresponding operation. For $`p=-1`$ the whole-film spectrum is spin degenerate, yet $`D_t`$ need not vanish because PT interchanges the faces. For $`p=+1`$ the two faces add, but symmetry does not require a nonzero splitting.

For each energy rank *n*, define $`\Delta_n=\epsilon_{n\uparrow}-\epsilon_{n\downarrow}`$. The glide flips the spin and reflects $`q_x`$. Combining it with complex conjugation gives

$$
\Delta_n(-q_x,q_y)=\Delta_n(q_x,-q_y)=-\Delta_n(q_x,q_y).\tag{3}
$$

Both axes and their zone-edge counterparts are nodes. An analytic splitting near $`\Gamma`$ can start with $`q_xq_y`$, of $`d_{xy}`$ form. At crossings this statement about spectral symmetry does not assign an orbital character to a rank.

## Two coupled faces

A minimal Hamiltonian illustrates why energy degeneracy and local spin contrast are compatible. Let $`\tau_z=\pm1`$ label the two faces, $`s=\pm1`$ the spin, *t* a real hybridization, and $`h=D\sin(2\pi q_x)\sin(2\pi q_y)`$ an allowed exchange field. Relative to a common dispersion, take

$$
H_s=t\tau_x+\frac{sh}{2}[(1+p)\mathbb{I}+(1-p)\tau_z].\tag{4}
$$

For odd *N* the energies are $`sh+\eta|t|`$, with $`\eta=\pm1`$. For even *N* both spins have energies $`\eta\sqrt{t^2+h^2}`$, yet their weights on the top face differ by $`\eta h/\sqrt{t^2+h^2}`$, opposite to the bottom face. A potential imbalance $`V\tau_z`$ changes the even-*N* energies to $`\eta\sqrt{t^2+(V+sh)^2}`$. The model thus predicts a reversal of the splitting on exchanging the biased face.

![Figure 2: Mirror reversal](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig2.png)

**[Figure 2](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig2.png).** Mirror test at fixed potential for the relaxed G-type films. At each rank *n*, the upper bar gives $`\Delta_n`$ at $`\mathbf q_0`$ and the lower bar at $`m_x\mathbf q_0`$. In (a) and (d), PT protects degeneracy. Gray bars show numerical residuals on a common $`\pm8\,\mu`$eV scale. In (b) and (c), blue and orange bars show the sign reversal for odd *N*, on separate meV scales.

## Electronic structure

We modeled neutral slabs in Quantum ESPRESSO 7.6 [8, 9, 10] with scalar-relativistic projector augmented waves [11], PBE [12], and $`U_{\mathrm{eff}}=6`$ eV on Gd $`4f`$ orbitals [13]. The in-plane periods were 5.251 and 5.301 Å, with an initial vacuum gap of 18 Å. We used 50 and 400 Ry cutoffs for wave functions and density, a shifted $`2\times2\times1`$ mesh, and 0.01 Ry Gaussian smearing unless noted. For each termination at $`L=5`$ and 7, we relaxed the ions at fixed cell first for G-type order and then independently for parallel alignment starting from the relaxed *G* structure. All eight optimizations met the force-component and energy thresholds of $`5\times10^{-4}`$ Ry/bohr and $`10^{-5}`$ Ry. We measure thickness *d* between the mean heights of the two outermost cation planes in the relaxed *G* structure.

We quantify the splitting across eight levels by

$$
S_8(\mathbf q)=\left[\frac{1}{8}\sum_{n=r-7}^{r}
\Delta_n(\mathbf q)^2\right]^{1/2},\quad r=N_e/2 ,\tag{5}
$$

where $`N_e`$ is the valence electron count per cell. This choice of *r* does not assume a gap. The root mean square avoids cancellation between levels with opposite signs; we use $`\Delta_n`$ to test sign reversals.

Adding two chemical planes increases *N* by one. The termination that permits splitting therefore switches from GdO at $`L=5`$ to AlO₂ at $`L=7`$ [Fig. 1(e)]. Both films have three Gd planes, but only one retains a large splitting after relaxation.

## Relaxation reverses the amplitude hierarchy

At bulk-truncated coordinates, $`S_8(\mathbf q_0)`$ is larger for seven-plane AlO₂ (77.84 meV) than for five-plane GdO (29.14 meV). Relaxation reduces the former by 99.0% to 0.790 meV and the latter by 31.4% to 20.00 meV. The five-plane GdO film thus exhibits a 25-fold larger splitting at $`\mathbf q_0`$ after relaxation. For even *N*, the relaxed SCF residuals are 0.00155 meV for five-plane AlO₂ and 0.00096 meV for seven-plane GdO.

All four relaxed films retain the G-type spin signs and have net moments below $`2.2\times10^{-5}\,\mu_B`$ per cell. We tested the spin density under each operation, including the translation phase of the glide. The relative residual for the spin-reversing glide is below $`6\times10^{-6}`$ throughout. For even *N*, spin-reversing inversion gives residuals of $`4.7\times10^{-6}`$ and $`3.0\times10^{-6}`$ at $`L=5`$ and 7, respectively. For odd *N*, the residual for spin-preserving $`m_z`$ is below $`3\times10^{-7}`$ at both thicknesses.

## Mirror reversal and nodes

The shifted SCF mesh includes $`\mathbf q_0`$ but misses $`\Gamma`$ and the axes. For each relaxed film we rediagonalized the Hamiltonian at fixed potential at $`(\pm1/4,\pm1/4)`$, $`\Gamma`$, $`(1/4,0)`$, and $`(0,1/4)`$.

For five-plane GdO, $`\Delta_{102}`$ changes from +20.322 to -20.319 meV under $`m_x`$ [Fig. 2(b)]. For seven-plane AlO₂, the corresponding $`\Delta_{132}`$ changes from +0.347 to -0.351 meV [Fig. 2(c)]. Rank 127 alone contributes about 75% of $`S_8^2`$ at $`\mathbf q_0`$ in this fixed-potential test. A second quartet at $`(\pm3/16,\pm5/16)`$ confirms the sign pattern: at positive $`q_y`$, $`\Delta_{132}`$ changes from +0.367 to -0.370 meV on reversing $`q_x`$. Across both quartets and all eight ranks, the largest absolute sum of mirror-related differences is 0.0036 meV or less. The largest axial $`S_8`$ including $`\Gamma`$ is 0.00091 meV. The weak signal thus retains the $`d_{xy}`$ sign pattern of Eq. (3).

For seven-plane GdO [Fig. 2(d)], $`\Delta_{141}`$ remains $`+6.64\,\mu`$eV at both mirror points when the diagonalization threshold is tightened from $`10^{-8}`$ to $`10^{-10}`$ Ry at fixed density. With $`S_8(\mathbf q_0)=2.37\,\mu`$eV comparable to the axial residuals, we resolve no physical splitting.

Before relaxation, ranks 132 and 133 of seven-plane AlO₂ at $`\mathbf q_0`$ lie more than 0.39 eV from other levels. Their spin centroid difference reverses from +56.53 to -56.58 meV under $`m_x`$. A $`\Gamma`$-centered $`4\times4\times1`$ SCF mesh gives $`S_8=75.32`$ meV for this geometry. The relaxed sub-meV value still requires a denser mesh check. The seven-plane optimizations met the convergence criteria but reported floating-point flags on exit.

We also reversed both Gd spins in the three-plane AlO₂ film ($`N=1`$) at fixed coordinates. At $`\mathbf q_0`$, $`\Delta_{53}`$ changes from -148.61 to +148.60 meV. Reflecting the momentum in the original domain gives +148.58 meV. Both domains have net moments below $`5\times10^{-5}\,\mu_B`$ per cell. The mirror operation within one domain thus reproduces the sign change induced by reversing the magnetic order.

### Table I

Thickness, spin splitting, and magnetic energies of symmetric films. *L* counts chemical planes and $`N_{\rm Gd}`$ counts Gd atoms per cell. The outer cation spacing *d* and $`S_8(\mathbf q_0)`$ refer to the relaxed *G* state. $`R_G=(F_G^{\rm fixed}-F_G^{\rm relaxed})/N_{\rm Gd}`$ is the relaxation energy gain. $`\Delta F=(F_{\parallel}-F_G)/N_{\rm Gd}`$ compares the two orders at bulk-truncated coordinates or after separate relaxations. Energies $`R_G`$ and $`\Delta F`$ are in meV per Gd. $`M_{\parallel}`$ is the relaxed parallel moment in $`\mu_B`$ per cell.

| L | Faces | Gd atoms | d (nm) | S₈ (meV) | R<sub>G</sub> | ΔF fixed | ΔF relaxed | M<sub>∥</sub> |
|---:|:---|---:|---:|---:|---:|---:|---:|---:|
| 5 | AlO₂ | 4 | 0.743 | 0.00155 | 812.02 | -23.15 | -81.08 | 30 |
| 5 | GdO | 6 | 0.732 | 20.00 | 366.12 | -72.03 | -80.10 | 44 |
| 7 | AlO₂ | 6 | 1.126 | 0.790 | 719.40 | -15.04 | -52.28 | 44 |
| 7 | GdO | 8 | 1.102 | 0.00096 | 392.27 | -53.82 | -60.31 | 58 |

![Figure 3: Surface contrasts](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig3.png)

**[Figure 3](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig3.png).** Outer-plane spin spectra of the relaxed five-plane G-type films at $`\mathbf q_0`$. Top and bottom contrasts (a) cancel for AlO₂ faces and (b) coincide for GdO faces. Vertical scales differ. The Gaussian width is 50 meV and each film has its own Fermi-level reference.

## The local signal in a degenerate film

Figure 3 tests Eq. (2) using the wave functions rather than the eigenvalue differences. We sum squared projections onto Löwdin-orthogonalized atomic orbitals of each plane, without averaging the projections over symmetry operations. Summing all computed states with a common spectral kernel makes the result insensitive to rotations of an exactly degenerate orbital basis within each spin block. We define a two-face contrast

$$
C_\pm=\frac{\int_W |D_t\pm D_b|\,dE}
{\int_W\sum_{s}(A_{ts}+A_{bs})\,dE},
\quad W=E_F\pm0.5\ {\rm eV},\tag{6}
$$

and use the analogous one-face ratio $`C_t`$ with only the top plane in both integrands.

At $`\mathbf q_0`$, the AlO₂ film has $`C_t=2.182\%`$, yet $`C_+=0.00079\%`$ and $`C_-=2.182\%`$. Replacing each pair of equal-rank spin energies by their mean at fixed projection weights leaves $`C_t`$ unchanged to the precision shown. The local contrast therefore survives removal of the numerical residuals in Fig. 2(a). For GdO, $`C_+=18.075\%`$ and $`C_-<10^{-6}\%`$. Gaussian widths of 20, 50, and 100 meV all suppress $`C_+`$ for AlO₂ and $`C_-`$ for GdO. The contrast magnitudes depend on resolution and the choice of projectors.

## Breaking face equivalence

In the relaxed five-plane AlO₂ film, we moved the four oxygen atoms on one face inward by 0.05 Å and held all other atoms fixed. This removes inversion but preserves the glide at fixed composition and plane count.

The displacement raises $`S_8(\mathbf q_0)`$ from 0.00155 to 7.34 meV on the SCF mesh. The fixed-potential test gives the same 7.34 meV, with $`\Delta_{93}`$ reversing from -1.597 to +1.597 meV under $`m_x`$ [Fig. 4]. The net moment is $`8.3\times10^{-7}\,\mu_B`$ per cell and the spin-density glide residual is $`4.2\times10^{-6}`$. Tightening the SCF threshold from $`10^{-8}`$ to $`10^{-11}`$ Ry reduces the largest axial difference from 0.223 to 0.0013 meV and the mirror mismatch from 0.156 to 0.0026 meV across ranks 86–93. We report the tighter result. Periodic-image fields may affect its magnitude in the absence of a dipole correction.

![Figure 4: Oxygen displacement](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig4.png)

**[Figure 4](https://mest-helix.github.io/GdAlO3-film-parity/figures/Fig4.png).** Fixed-potential test after displacing oxygen on one face of the five-plane AlO₂ film. (a) $`\Delta_{93}`$ at the seven calculated momenta, in reciprocal lattice units. Filled symbols give the signed differences in meV; open circles mark values below 0.0013 meV in magnitude. No interpolation is used. (b) The two spin spectra interchange under reflection, as seen from the opposite differences at each rank.

Moving the four oxygen atoms on *each* face inward by the same amount preserves ionic inversion. The electronic solution, however, carries $`1.994\,\mu_B`$ per cell and has a spin-density residual of 0.129 under inversion with spin reversal. It therefore fails the compensation test.

## Role of magnetic stacking

In unrelaxed five-plane AlO₂, switching from *G*- to *C*-type order makes inversion preserve the spin labels. At fixed coordinates, $`S_8(\mathbf q_0)`$ rises from 0.0024 to 63.46 meV. The parity rule is specific to the magnetic stacking.

## Magnetic competition

Parallel alignment is lower in energy in all four films before and after relaxation (Table I). From five to seven planes, its advantage after relaxation falls from 81.08 to 52.28 meV per Gd for AlO₂ and from 80.10 to 60.31 meV per Gd for GdO. The largest splitting and the lowest cost of G-type order occur in different films.

Subtracting half the smearing contribution from the energy functional *F* leaves the ordering unchanged. For AlO₂ and GdO faces, respectively, the corrected relaxed $`\Delta F`$ values are -100.30 and -92.24 meV per Gd at $`L=5`$, and -65.26 and -69.43 meV per Gd at $`L=7`$.

The alternating planes carry opposite formal charges [14]. Each $`\Delta F`$ compares magnetic orders at fixed stoichiometry and termination.

## Experimental test

Spin-integrated ARPES can resolve two branches, as in CrSb [4], but not the sign of $`\Delta_n`$. For a single domain, spin-independent probe weights $`w_t`$ and $`w_b`$ give a surface contrast $`(w_t+p w_b)D_t`$. Unequal weights can thus yield a signal even for spin-degenerate bands. Spin-resolved ARPES should test whether the two spin branches exchange order under $`q_x\to-q_x`$ at fixed $`q_y`$.

## Conclusion

The five-plane GdO-terminated film ($`d=0.73`$ nm) shows the strongest altermagnetic splitting for G-type order. Its $`S_8(\mathbf q_0)`$ reaches 20.00 meV, compared with 0.790 meV for seven-plane AlO₂ ($`d=1.13`$ nm), despite both films having three Gd planes. Five-plane AlO₂ and seven-plane GdO remain spin degenerate. The experimental challenge is to stabilize G-type order in the five-plane GdO film, where parallel alignment is lower in energy by 80.10 meV per Gd.

## References

1. L. Šmejkal, J. Sinova, and T. Jungwirth, [Phys. Rev. X **12**, 031042 (2022)](https://doi.org/10.1103/PhysRevX.12.031042).

2. S. Zeng and Y.-J. Zhao, [Phys. Rev. B **110**, 054406 (2024)](https://doi.org/10.1103/PhysRevB.110.054406).

3. S. Sorn, C. Singh, L. Plucinski, G. Bihlmayer, Y. Mokrousov, and W. Wulfhekel, Projected altermagnetism by symmetry reduction at surfaces and in thin films, [arXiv:2606.18964 (2026)](https://arxiv.org/abs/2606.18964).

4. S. Reimers *et al.*, Direct observation of altermagnetic band splitting in CrSb thin films, [Nat. Commun. **15**, 2116 (2024)](https://doi.org/10.1038/s41467-024-46476-5).

5. S. Quézel, J. Rossat-Mignod, and F. Tchéou, [Solid State Commun. **42**, 103 (1982)](https://doi.org/10.1016/0038-1098(82)90361-1).

6. Bilbao Crystallographic Server, [MAGNDATA entry 0.410, GdAlO₃](https://www.cryst.ehu.eus/magndata/index.php?this_label=0.410).

7. A. Togo, K. Shinohara, and I. Tanaka, [Sci. Technol. Adv. Mater. Methods **4**, 2384822 (2024)](https://doi.org/10.1080/27660400.2024.2384822).

8. P. Giannozzi *et al.*, [J. Phys.: Condens. Matter **21**, 395502 (2009)](https://doi.org/10.1088/0953-8984/21/39/395502).

9. P. Giannozzi *et al.*, [J. Phys.: Condens. Matter **29**, 465901 (2017)](https://doi.org/10.1088/1361-648X/aa8f79).

10. P. Giannozzi *et al.*, [J. Chem. Phys. **152**, 154105 (2020)](https://doi.org/10.1063/5.0005082).

11. P. E. Blöchl, [Phys. Rev. B **50**, 17953 (1994)](https://doi.org/10.1103/PhysRevB.50.17953).

12. J. P. Perdew, K. Burke, and M. Ernzerhof, [Phys. Rev. Lett. **77**, 3865 (1996)](https://doi.org/10.1103/PhysRevLett.77.3865).

13. S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys, and A. P. Sutton, [Phys. Rev. B **57**, 1505 (1998)](https://doi.org/10.1103/PhysRevB.57.1505).

14. P. W. Tasker, [J. Phys. C **12**, 4977 (1979)](https://doi.org/10.1088/0022-3719/12/22/036).
