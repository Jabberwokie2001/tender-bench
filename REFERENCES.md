# References & Prior Art

Foundational papers, code lineages, and collaboration notes informing `tender-bench`.

## Topology Optimization & Load-Path Extrusion
- **Ole Sigmund (2001)** — *A 99 line topology optimization code written in Matlab*, Structural and Multidisciplinary Optimization 21(2), 120-127. Canonical Q4 plane-stress SIMP compliance formulation, sensitivity filter, and Optimality Criteria update.
- **Erik Andreassen, Anders Clausen, Mattias Schevenels, Boyan S. Lazarov, and Ole Sigmund (2011)** — *Efficient topology optimization in MATLAB using 88 lines of code* (`top88`), Structural and Multidisciplinary Optimization 43(1), 1-16. Vectorized sparse triplet assembly (`iK`, `jK`, `sK`) and density filtering mirrored in `scripts/simp_2d_extrude.py`.
- **Martin P. Bendsøe and Ole Sigmund (2003)** — *Topology Optimization: Theory, Methods, and Applications* (Springer). Multi-load compliance, length-scale control, and smooth rib blending for structural brackets.

## Mesh Verification & Async Collaboration
- **Dr. Kostas Georgiou (`drkostas`)** — `3d-base` and `3d-review`: watertight/connected-component checks, inward-ray wall-thickness checks, and planted-fault verification gates.
- **Malcolm Ocean (2021-2023)** — *21st century barn-raising* proposal (Aug 2021) and cross-timezone coordination retrospective (Apr 2023), motivating asynchronous artifact packets over live day-long events.
- **Phext (`jonas.phext`)** — Plain-text sparse coordinate index (`1.1.1/1.1.1/1.1.2` tender board, `1.1.1/1.1.1/1.1.3` submissions) paired with untracked local `quarantine/` SHA-256 verification.
