---
title: "Rapid Prediction of Stiffness, Strength, and Failure Modes for Stretch-Dominated Mechanical Metamaterials (arXiv 2612.43677)"
type: source
related:
  - concepts/fdm-part-strength-prediction.md
updated: 2026-12-30
read_status: read
maturity: draft
location: cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf
---

## Raw Concept

| Field | Value |
|-------|-------|
| Title | Rapid Prediction of Stiffness, Strength, and Failure Modes for Stretch-Dominated Mechanical Metamaterials |
| Authors | Lucas Stevenson, Kaijie Jin, Gavin Tincher, Rayan Pasha, Rong Jin, Ryan Watkins, Xingsheng Sun |
| Affiliation | Department of Mechanical and Aerospace Engineering, University of Kentucky; Jet Propulsion Laboratory, Caltech |
| Type | Preprint, arXiv 2612.43677v1 [cond-mat.mtrl-sci], 27 Dec 2026 |
| arXiv | 2612.43677 (2026-12-27) |
| Location | `cemini-egress-fi:/opt/cemini-bulk/research/3d-printing/arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf` |
| URL | https://arxiv.org/abs/2612.43677 |
| Pages | 46 |
| Read status | read |

## Narrative

This paper predicts the stiffness, strength, and failure mode of stretch-dominated lattice metamaterials (octet-truss) with two cheap models. Bar-element finite element analysis (FEA) gives the elastic response and first-strut failure. Static limit analysis (LA), solved as a linear program, gives the global collapse load and lets forces redistribute after the first strut fails [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.3].

### Method

Struts are linearly elastic–perfectly plastic. Tensile capacity is A·σy; compressive capacity is the lesser of A·σy and the Euler buckling load. The model is verified against analytical octet-truss solutions and validated by uniaxial compression of printed PETG lattices from 1×1×1 to 5×5×5 unit cells (five specimens each), against ANSYS solid-element models with five imperfection patterns each [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.9].

### Print settings and measured material data

- Bambu Lab P1S, 0.2 mm nozzle, 3DXTECH PETG; layer height 0.1 mm, line width 0.22 mm, maximum wall loops (about three per strut, solid), 15 mm/s, 5 mm brim, bed 80 °C, nozzle 255 °C first layer and 265 °C after, flow 1.025, both fans 90%, lid and door open [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.9].
- Strut slenderness l/a = 13. Caliper measurement of 40 struts: mean diameter 1.301 mm, standard deviation 0.027 mm [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.10].
- Printed PETG dogbone modulus: Es = 1971.1 MPa along 0°, 1801.6 MPa along 90° [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.10].

### Results

- Effective modulus E*: the largest FEA-LA error is 11.8% at 5×5×5, against 0.5% for ANSYS [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.20]. After calibration the 5×5×5 errors are 6.0% (yield strength), 12.6% (yield strain), 5.9% (max strength); ANSYS errors are 15.4%, 15.0%, 6.9% [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.21].
- Load redistribution: peak load exceeds first-strut-failure load by 23.5%, 21.0%, 18.3%, 17.8% for the 2×2×2 to 5×5×5 lattices [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.21].
- Cost: 5×5×5 ANSYS takes 13.41 h wall on 128 cores (1716.82 CPU-hours); MATLAB FEA-LA takes 2.662 s on one core (7.39×10⁻⁴ CPU-h). The ratio spans 10^6.4 to 10^7.0, mean log10 6.66 [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.25].
- Parametric study: uniaxial FEA failure ratio falls from about 0.67 at 1×1×1 to near zero, while LA stays 0.33–0.50 [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.29]. Biaxial: FEA about 0.33, LA 0.41–0.47. Triaxial: about 1.0 for both [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.30].

### Fit and limits

Strong FFF fit: detailed P1S/PETG settings, measured lattice hardening data, and a part-level design method for lattice parts. Author-stated limits: stretch-dominated lattices only; the bar model ignores bending-dominated deformation, joint detail, stress concentrations, post-buckling evolution, fracture, strut contact, and progressive damage [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.31]. One material, one printer, one load case family; tests stop at the first peak. [TENTATIVE — one source]

## Snippets

> "The results demonstrate that the proposed framework achieves accuracy comparable to solid-element simulations while reducing computational cost by approximately six to seven orders of magnitude." [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.1]

> "The designed lattices were then 3D printed through fused deposition modeling (FDM) using a Bambu Lab P1S equipped with a 0.2 mm diameter nozzle." [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.9]

> "Digital caliper measurements of 40 randomly selected struts yielded a mean diameter of d̄ = 1.301 mm and a standard deviation of sd = 0.027 mm." [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.10]

> "Specifically, the maximum load capacity exceeds the first-strut-failure load by 23.5%, 21.0%, 18.3%, and 17.8% for the 2 × 2 × 2, 3 × 3 × 3, 4 × 4 × 4, and 5 × 5 × 5 lattices, respectively." [Source: arxiv-2612.43677-rapid-prediction-of-stiffness-strength-and-failu.pdf p.21]
