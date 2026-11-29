# RSA: the hardness of RSA and of the families studied beside it

**Scope.** This directory is the RSA work: integer factoring (RSA) and the families of public-key hardness studied with it. It does not contain, and does not point to, the SHA-1 work (UDEO) or the LLM work (GPI). A paper for this work is stubbed in [`RSA_paper_STUB.md`](RSA_paper_STUB.md) (working name only).

**Honest scope.** No factoring or key-recovery capability is claimed or shown anywhere here; the null results are kept as results (`CLAUDE_CODE_CONTRIBUTION_2026-07-10.md`, `hash_collision_demo.py`).

| file | family | what it is |
|---|---|---|
| `RSA_DEMO.py` | RSA | the RSA private-key-recovery engine: three candidate mechanisms scored against controls (it says in its header that it is not UDEO: N = p·q carries no frequency) |
| `fermat_sedenion_test.py` | RSA | the Fermat–sedenion factoring conjecture: do the Hyperwebster addresses of a = (p+q)/2, b = (q−p)/2 land on zero-divisor pairs |
| `hash_collision_demo.py` | RSA | does the same content give the same hash for different (e, d) key pairs; the embedding-injectivity null result |
| `rsa_zero_divisor_poc.py` | RSA | private-key degeneration at the zero-divisor boundary (split out of the former `udeo_poc.py` on 2026-11-29) |
| `rsa_laplacian_demo.py` | RSA | factor pairs and the motion correlation in zero-divisor space (split out of the former `hypercomplex_laplacian.py`) |
| `CLAUDE_CODE_CONTRIBUTION_2026-07-10.md` | RSA | the mathematics and the controls of one session, with its null results |
| `secp256k1_locus.py`, `secp256k1_locus_results.md`, `secp256k1_locus_results.json` | discrete-logarithm family (elliptic curves) | the zero-divisor locus engine for secp256k1 |
| `pqc_nshape_engine.py`, `post_quantum_nshape.md` | lattice family (post-quantum) | the N-shape analysis of NTT-based lattice schemes |

Related notes, in the shared folders and by method: `../wiki/rsa/` (the digit-by-digit factor-search law; the ℓ_p circles, Fermat curves and the two factoring conics), `../references/rsa/` (where RSA lives in the logistic bifurcation diagram).

**Placement note (2026-11-29).** The rule given was "RSA is RSA and the families of hardness". The elliptic-curve file (`secp256k1_*`) and the lattice files (`pqc_*`, `post_quantum_nshape.md`) are placed here as families of public-key hardness. If you read the families more narrowly, they move out with `git mv`; nothing else depends on the placement. `secp256k1_locus.py` is byte-identical to the version whose SHA-256 a disclosure record pins (73e0ac3c…), so it was moved and not edited.
