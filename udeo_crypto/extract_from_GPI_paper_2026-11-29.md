# Text moved out of the GPI paper and README (2026-11-29)

Moved verbatim when the repository was disambiguated (UDEO = SHA-1; RSA and its families; GPI = the LLM work). The GPI paper (`GPI_LLMVulnerability/GPI_WhiteHat_Paper.md`, section 11) and README ("Relation to UDEO") discussed the UDEO disclosure, including a table of primitives that lists RSA, ECC, post-quantum and infrastructure rows. The table is a table of the UDEO disclosure's *threat model* as written in June 2026 (status words are those of that date, e.g. "DIRECT", "HIGH PRIORITY"); it is kept here as a record, not as a current claim.

## From the paper, section 11

### UDEO (User-Defined Envelope Overload) — TuringStack, 2026

**CVE Status:** Submitted to MITRE via legacy submission form 2026-06-08. Confirmation received. Awaiting MITRE evaluation and assignment decision.  
**Embargo:** 180-day NIST coordinated disclosure. **Do not publish UDEO before CVE assignment.**  
**TuringStack:** `TuringStack/zero_divisor_attack.md` — public repository, theoretical disclosure only.

UDEO is the author's prior identified attack class: zero-divisor attacks on cryptographic
primitives via the sedenion algebra of the Cayley-Dickson tower.

**Summary:** In the sedenion algebra 𝕊 (16-dimensional), there exist pairs (a,b) with a≠0, b≠0
such that a·b = 0. These zero-divisors are structured — 84 directed pairs, 42 classes —
and form a navigable locus. UDEO crafts cryptographic inputs (the "user-defined envelope")
to drive the system's algebraic state toward this locus, causing the invertibility assumptions
of ECC, hash functions, and potentially post-quantum primitives to fail.

**This is a classical attack — no quantum computer required.**

**Affected algorithms (current analysis):**

```
Algorithm / System          Status              Notes
─────────────────────────────────────────────────────────────────────
RSA                         INDIRECT            modular arithmetic; boundary exposure
ECDSA / ECDH                DIRECT              ECC relies on division algebra property
  P-256, P-384, P-521       UNDER ANALYSIS      Reachability of ZD locus: open question
  Curve25519                UNDER ANALYSIS      Montgomery form; ZD adjacency unknown
  secp256k1                 HIGH PRIORITY       Bitcoin/Ethereum; efficiency parameters
SHA-1                       POST-HOC EXPLAINED  SHAttered = unknowing ZD event
SHA-256 / SHA-3             UNDER ANALYSIS      Compression state ZD mapping: open
CRYSTALS-Kyber / ML-KEM     OPEN INVESTIGATION  n=256 = T_256 level; NTT ring structure
  (FIPS 203, post-quantum)                      Dimensional coincidence warrants formal study
CRYSTALS-Dilithium          OPEN INVESTIGATION  Same ring structure as Kyber
FALCON                      OPEN INVESTIGATION  NTRU lattice; different algebraic profile
Kubernetes (k8s)            INFRASTRUCTURE      All ECDSA P-256 control-plane surfaces
  Control plane TLS         DIRECT (via ECC)    kubeadm default = ECDSA P-256
  etcd TLS                  DIRECT (via ECC)    Cluster secrets in transit
  Service account tokens    INDIRECT (via RSA)  Pre-1.24: no-expiry tokens
  Ingress/cert-manager      DIRECT (via ECC)    Let's Encrypt ECDSA by default
```

GPI and UDEO are conceptually related (both exploit structural boundaries invisible to
current monitoring) but technically independent. UDEO targets algebraic structure in
cryptographic primitives. GPI targets the representational boundary in LLM safety systems.
The common thread is the sedenion Cayley-Dickson framework — the same mathematical
structure that identifies both attack classes.


## From the README of the GPI directory

## Relation to UDEO

UDEO (User-Defined Envelope Overload) in the parent TuringStack directory targets
algebraic structure in cryptographic primitives (ECC, SHA-1) via sedenion zero-divisors.

GPI targets representational space boundaries in LLM safety systems via geometric priors.
Different attack class. Same white-hat principle. Same underlying mathematical framework
(Ainulindale / sedenion Cayley-Dickson tower).
