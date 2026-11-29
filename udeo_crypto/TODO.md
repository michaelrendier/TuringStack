# UDEO (SHA-1): TODO

(Split out of the former repository-wide `TODO.md` on 2026-11-29; the lines are the original text, except for the note in brackets.)


## 1. UDEO CVE / Embargo

- [x] CVE submitted 2026-06-08 via MITRE CVE submission portal
- [ ] Watch for CVE ID assignment email. On receipt:
      - Update UDEO paper with CVE ID in §1 and acknowledgements
      - Submit to arXiv (cs.CR + math.NT cross-list)
      - Notify IACR for Crypto 2027 submission window (180-day NIST embargo from CVE submission)

---

## 3. UDEO Technical Targets

- [ ] Verify {4, 8, 4} invariant subspace split across all 42 canonical ZD classes
      Not just canonical (e₁+e₁₀)/√2 — run `ValaQuenta/zero_lattice_operator.py` across all 42.
      Singular values: [0×4, 1×8, √2×4]. Confirm √2 is exact (matches GAP = 1/(1000√2)).
      [Note, 2026-11-29: the identification of GAP with 1/(1000√2) is retracted (ACA-001, `ContextPlease/AI_CONSTRUCTION_ARTEFACTS.md`); the {4, 8, 4} split itself is an algebra fact to verify.]

---

## 4. White Hat Paper Status

- [x] paper.tex / paper_outline.md — UDEO mathematical framework complete
- [x] STIX bundle, DISCLOSURE_CHECKLIST.md, zero_divisor_attack.md — complete
- [ ] Update UDEO paper with CVE ID in §1 and acknowledgements (when ID assigned)
- [ ] IACR Crypto 2027 submission after 180-day NIST embargo
- [ ] arXiv preprint: cs.CR + math.NT cross-list after CVE ID assigned
