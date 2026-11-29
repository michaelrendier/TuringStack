# LAYOUT_MAP: where everything moved (2026-11-29)

The repository was disambiguated so that each directory holds one method: **UDEO = SHA-1** (`udeo_crypto/`), **RSA and its families** (`RSA/`), **GPI = the LLM vulnerability** (`GPI_LLMVulnerability/`), plus the shared `references/` and `wiki/`. Every file below moved with `git mv` (history is intact: `git log --follow <new path>`). Files that served two methods were split, and the rows below say so. Nothing was deleted.

## Moves (old path → new path)

| old | new |
|---|---|
| `BSD_Crypto/README.md` | `references/BSD_Crypto/README.md` |
| `BSD_Crypto/algorithms.csv` | `references/BSD_Crypto/algorithms.csv` |
| `BSD_Crypto/collect_bsd_crypto.py` | `references/BSD_Crypto/collect_bsd_crypto.py` |
| `BSD_Crypto/security_ports_15.csv` | `references/BSD_Crypto/security_ports_15.csv` |
| `BSD_Crypto/summary.json` | `references/BSD_Crypto/summary.json` |
| `CLAUDE_CODE_CONTRIBUTION_2026-07-10.md` | `RSA/CLAUDE_CODE_CONTRIBUTION_2026-07-10.md` |
| `DISCLOSURE_CHECKLIST.md` | `udeo_crypto/DISCLOSURE_CHECKLIST.md` |
| `Gemini_Generated_Image_Breaking_Enigma.png` | `udeo_crypto/Gemini_Generated_Image_Breaking_Enigma.png` |
| `MITRE_UPDATE_20260617.md` | `udeo_crypto/MITRE_UPDATE_20260617.md` |
| `TIM_STOUT_COVER.md` | `udeo_crypto/TIM_STOUT_COVER.md` |
| `UDEO_Cryptographic_Vulnerability.md` | `udeo_crypto/UDEO_Cryptographic_Vulnerability.md` |
| `fermat_sedenion_test.py` | `RSA/fermat_sedenion_test.py` |
| `hash_collision_demo.py` | `RSA/hash_collision_demo.py` |
| `hypercomplex_laplacian.py` | `udeo_crypto/hypercomplex_laplacian.py` |
| `oops.py` | `udeo_crypto/oops.py` |
| `paper.pdf` | `udeo_crypto/paper.pdf` |
| `paper.tex` | `udeo_crypto/paper.tex` |
| `paper_outline.md` | `udeo_crypto/paper_outline.md` |
| `post_quantum_nshape.md` | `RSA/post_quantum_nshape.md` |
| `pqc_nshape_engine.py` | `RSA/pqc_nshape_engine.py` |
| `references/logistic_bifurcation_ANNOTATED.png` | `references/rsa/logistic_bifurcation_ANNOTATED.png` |
| `references/logistic_bifurcation_RSA.md` | `references/rsa/logistic_bifurcation_RSA.md` |
| `references/logistic_bifurcation_RSA.png` | `references/rsa/logistic_bifurcation_RSA.png` |
| `references/logistic_bifurcation_WORK.png` | `references/rsa/logistic_bifurcation_WORK.png` |
| `references/logistic_bifurcation_windows_of_order.md` | `references/rsa/logistic_bifurcation_windows_of_order.md` |
| `references/logistic_bifurcation_windows_of_order.png` | `references/rsa/logistic_bifurcation_windows_of_order.png` |
| `references/make_rsa_bifurcation.sh` | `references/rsa/make_rsa_bifurcation.sh` |
| `secp256k1_locus.py` | `RSA/secp256k1_locus.py` |
| `secp256k1_locus_results.json` | `RSA/secp256k1_locus_results.json` |
| `secp256k1_locus_results.md` | `RSA/secp256k1_locus_results.md` |
| `sha1_chladni_figure.png` | `udeo_crypto/sha1_chladni_figure.png` |
| `sha1_chladni_figure.py` | `udeo_crypto/sha1_chladni_figure.py` |
| `sha1_chladni_stability.png` | `udeo_crypto/sha1_chladni_stability.png` |
| `sha1_chladni_stability.py` | `udeo_crypto/sha1_chladni_stability.py` |
| `sha1_demonstration.md` | `udeo_crypto/sha1_demonstration.md` |
| `sha1_zero_divisor_demo.py` | `udeo_crypto/sha1_zero_divisor_demo.py` |
| `sha1_zero_divisor_engine.py` | `udeo_crypto/sha1_zero_divisor_engine.py` |
| `sha256_iv_zero_divisor_demo.py` | `udeo_crypto/sha256_iv_zero_divisor_demo.py` |
| `shattered_data/shattered-1.pdf` | `udeo_crypto/shattered_data/shattered-1.pdf` |
| `shattered_data/shattered-2.pdf` | `udeo_crypto/shattered_data/shattered-2.pdf` |
| `stix_bundle_udeo.json` | `udeo_crypto/stix_bundle_udeo.json` |
| `the_emerger.py` | `references/the_emerger.py` |
| `the_emerger_output.txt` | `references/the_emerger_output.txt` |
| `udeo_crypto/RSA_DEMO.py` | `RSA/RSA_DEMO.py` |
| `udeo_poc.py` | `udeo_crypto/udeo_poc.py` |
| `wiki/Digit-by-Digit-Factor-Search-Law-2026-10-14.md` | `wiki/rsa/Digit-by-Digit-Factor-Search-Law-2026-10-14.md` |
| `wiki/Lp-Circles-Fermat-Curves-and-the-Two-Factoring-Conics-2026-10-15.md` | `wiki/rsa/Lp-Circles-Fermat-Curves-and-the-Two-Factoring-Conics-2026-10-15.md` |
| `wiki/SHA1-Real-Collision-Geometry-2026-07-17.md` | `wiki/udeo/SHA1-Real-Collision-Geometry-2026-07-17.md` |
| `wiki/ZD-locus-equatorial-geodesic-2026-09-01.md` | `wiki/shared/ZD-locus-equatorial-geodesic-2026-09-01.md` |

## Splits (one file that served two methods became two)

| former file | stays (method) | split out (method) |
|---|---|---|
| `udeo_poc.py` | `udeo_crypto/udeo_poc.py`: the SHA-1 demonstrations (Demos 1, 2, 2b) | `RSA/rsa_zero_divisor_poc.py`: Part 4, RSA private-key degeneration, with a copy of the Cayley–Dickson class so the RSA directory does not depend on the SHA-1 work |
| `hypercomplex_laplacian.py` | `udeo_crypto/hypercomplex_laplacian.py`: the T₃₂ trace-Laplacian and the SHA-1 demos | `RSA/rsa_laplacian_demo.py`: `demo_rsa_laplacian` with the generic T₃₂ functions it needs |
| `GPI_LLMVulnerability/GPI_WhiteHat_Paper.md` section 11 and `GPI_LLMVulnerability/README.md` "Relation to UDEO" | the GPI text | `udeo_crypto/extract_from_GPI_paper_2026-11-29.md`: the UDEO subsection and its table of primitives, verbatim, as a record |
| `TODO.md` | `TODO.md` is now an index | `udeo_crypto/TODO.md`, `RSA/TODO.md`, `GPI_LLMVulnerability/TODO.md`, `wiki/shared/D15_Noether_Wiles_scope_TODO.md` (original lines) |
| `README.md` | the root `README.md` is now the index of the three methods | the former text is `udeo_crypto/README.md` (a scope note added under the title) |

## New files

`README.md` (root index), `LAYOUT_MAP.md`, `RSA/README.md`, `RSA/RSA_paper_STUB.md` (the stub of the RSA paper, working name only), `references/README.md`, `wiki/README.md`, and the TODO files above.

## Not moved on purpose

- `Netcup/` is local, private and ignored by git (hosting and legal material).
- **Hash-pinned files.** `udeo_crypto/stix_bundle_udeo.json` records the SHA-256 of `secp256k1_locus.py` (73e0ac3c…) and of `hypercomplex_laplacian.py` (6a9eac1a…). `RSA/secp256k1_locus.py` is byte-identical to the pinned version (moved, not edited). The pinned hash of `hypercomplex_laplacian.py` no longer matched before this reorganisation (the file had changed since the bundle was written) and the split above changes it further; the bundle is a historical record and is unchanged.
- **Disclosure records** (`udeo_crypto/DISCLOSURE_CHECKLIST.md`, `TIM_STOUT_COVER.md`, `MITRE_UPDATE_20260617.md`, `stix_bundle_udeo.json`) cite file names of the layout of June 2026 (for example `secp256k1_locus.py`, now `RSA/secp256k1_locus.py`). They are records of what was sent and are unchanged apart from a note at the top of each markdown file; use the table above to follow a name.
- `RSA/secp256k1_locus.py` still mentions `oops.py` and `Section 5.6 of the UDEO paper` in comments: it is hash-pinned, so it was not edited.
- `wiki/shared/ZD-locus-equatorial-geodesic-2026-09-01.md` holds a section "Consequence for factoring" (an RSA claim) inside a note about the shared algebra; left as written.
- `GPI_LLMVulnerability/GPI_WhiteHat_Paper.md` section 12 (the author's research programme) still names UDEO and TuringStack in lists; it describes the programme and was left as written.
- `udeo_crypto/paper.pdf` was built before the scope note added to `paper.tex` and is not rebuilt.
