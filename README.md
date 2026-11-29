# TuringStack

Cryptographic and AI-safety vulnerability research by Cody Michael Allison (ORCID 0009-0007-7239-6760). White hat. Nothing here is a working attack on a deployed system.

**Three methods, kept apart.** Each directory holds the work of ONE method and points only to work of that method. Material shared by all three (references and wiki notes) is in `references/` and `wiki/`, in per-method subfolders.

| directory | the method | what it is about |
|---|---|---|
| [`udeo_crypto/`](udeo_crypto/) | **UDEO** (the Unified Dimensional Entropy Oracle) | **SHA-1**: the zero-divisor boundary of the Cayley–Dickson algebra T₃₂ over GF(2), the named constants of SHA-1, the SHAttered collision; its paper, disclosure records and `shattered_data/` |
| [`RSA/`](RSA/) | **RSA and its families** | the hardness of **RSA** (integer factoring) and the families of public-key hardness studied beside it (the discrete-logarithm family: secp256k1; the lattice family: post-quantum); the engines, the null results and the stub of the RSA paper (working name) |
| [`GPI_LLMVulnerability/`](GPI_LLMVulnerability/) | **GPI** (Geometric Prior Injection) | the **LLM** vulnerability: representational-space bypass of token-based safety monitors; its disclosure paper |
| [`references/`](references/) | shared | the BSD cryptography census (`BSD_Crypto/`), figures and notes that support a method, in subfolders by method |
| [`wiki/`](wiki/) | shared | narrative notes, in subfolders `udeo/`, `rsa/`, `shared/` |

Rules (2026-11-29): UDEO is SHA-1 and only SHA-1. RSA is RSA and its families, and only that. GPI is the LLM work and only that. A file that served two methods was split (see `LAYOUT_MAP.md`), not copied silently. Nothing was deleted: every file moved with `git mv` (history intact) and every changed line is logged in `ContextPlease/INFRACTIONS.md`.

Where things moved from: [`LAYOUT_MAP.md`](LAYOUT_MAP.md). Install: [`INSTALL.md`](INSTALL.md). Licence: GPL v3 (`LICENSE`). Open work, per method: `udeo_crypto/TODO.md`, `RSA/TODO.md`, `GPI_LLMVulnerability/TODO.md`, and `wiki/shared/D15_Noether_Wiles_scope_TODO.md` (theory that belongs to none of the three).

`Netcup/` is local, private and ignored by git (hosting and legal material); it is not part of the repository.
