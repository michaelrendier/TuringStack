# RSA and its families: working paper (STUB, working name only)

**Status:** stub, 2026-11-29. A skeleton that points only to the RSA work of this repository (`RSA/`, `wiki/rsa/`, `references/rsa/`). No result is claimed beyond what those files already say; every section lists the file that carries its evidence, and an empty section is a to-do, not a claim.

**Working title (not final):** *The hardness of RSA and of the families beside it, read through zero-divisor and number-theoretic structure.*

**Author:** Cody Michael Allison. **Standing sections to add when drafted:** assistant note first (which parts were written by an AI system); provenance labels per component; the look-elsewhere count for every coincidence claim.

## 1. Scope and non-claims
What the paper is about: factoring (RSA) and the families of public-key hardness studied with it. What it is not: a factoring algorithm; any key recovery; any statement about SHA-1 or about language-model safety (separate works). Evidence: `README.md` of this directory; the null results in `CLAUDE_CODE_CONTRIBUTION_2026-07-10.md`.

## 2. Factoring (RSA)
- 2.1 The Fermat–sedenion factoring conjecture and its locality test: `fermat_sedenion_test.py`.
- 2.2 The three candidate key-recovery mechanisms, each scored against a control population: `RSA_DEMO.py`.
- 2.3 The embedding-injectivity null result (the first pass found an exact zero minimum distance in both the keys and the control): `hash_collision_demo.py`.
- 2.4 Private-key degeneration at the zero-divisor boundary: `rsa_zero_divisor_poc.py`.
- 2.5 Factor pairs and zero-divisor motion correlation: `rsa_laplacian_demo.py`.
- 2.6 The cost of the digit-by-digit factor search is the order of a unit group: `../wiki/rsa/Digit-by-Digit-Factor-Search-Law-2026-10-14.md`.
- 2.7 The ℓ_p circles, the Fermat curves and the two factoring conics: `../wiki/rsa/Lp-Circles-Fermat-Curves-and-the-Two-Factoring-Conics-2026-10-15.md`.
- 2.8 Where RSA lives in the logistic bifurcation diagram (a composite as a mode-lock of two orbits): `../references/rsa/logistic_bifurcation_RSA.md`.
- 2.9 Mathematics and controls of the 2026-07-10 session, with the d ≡ e (mod 4) proof and the null results: `CLAUDE_CODE_CONTRIBUTION_2026-07-10.md`.

## 3. The discrete-logarithm family
- 3.1 The zero-divisor locus of secp256k1: `secp256k1_locus.py`, `secp256k1_locus_results.md`, `secp256k1_locus_results.json`. (Placement under "families": see `README.md`.)

## 4. The lattice family
- 4.1 The N-shape analysis of NTT-based schemes: `post_quantum_nshape.md`, `pqc_nshape_engine.py`.

## 5. What is established, what is open
To be written from the files above; claims that came from a request that named its answer, or whose inputs equal the target, are recorded as such (the standing rule of the author's repositories, Prime Directive 5).

## 6. References
To be assembled from the files above and `../references/`.
