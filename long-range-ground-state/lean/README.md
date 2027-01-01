# Long-range ground-state construction · Lean audit

Lean 4.19.0 · `analytic_interface` · 6 modules · 115 kernel declarations

The audit verifies the propagation of Schmidt-tail and finite-precision truncation errors,
collective trimming viability, the polynomial bond and prefix bit-cost recurrences, and
exact rational Rayleigh selection under the stated local guarantees.

Kim et al., arXiv:2509.12014, Theorem 5 and Eq. (283), supply the Schmidt-tail input.
The Hamiltonian reduction, executable rational numerical routines, and their connection
to the checked guarantees remain open formalization steps.

[Download the replay archive](lean-audit.zip) · [Manifest](MANIFEST.json)

Run `python3 -B audit.py` from the extracted archive with the specified offline toolchain.
The replay verifies all kernel declarations against the three allowed dependencies and
compares two independent builds byte for byte.

ZIP SHA-256 `f2cf14d37fb47b8e2573f3883de52ec9c35b4a5a351a567a34b0652883f947a9`

Upstream archive `open-problems-and-solutions:research/logs/research-decisions/2027-01/flagship-core-lean-20270101/long-range-ground-state`
