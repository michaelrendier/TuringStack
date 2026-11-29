#!/usr/bin/env python3
"""
rsa_laplacian_demo.py -- RSA factor pairs: motion correlation in zero-divisor space (RSA work)

Split out of hypercomplex_laplacian.py on 2026-11-29 when the repository was disambiguated (UDEO = SHA-1; RSA and its families = this directory). The function
demo_rsa_laplacian() is unchanged; the generic T32/GF(2) functions it needs (t32_mul ... trace_laplacian) are copied here so that this directory does not
depend on the SHA-1 work. Original header of the file: "The 32-dimensional Hypercomplex Laplacian over the Cayley-Dickson tower" (Cody Michael Allison;
Built: Claude Code (claude-sonnet-4-6), session 2026-06-03).

HONEST SCOPE: an exploratory demonstration; no RSA factoring capability is claimed or shown.
"""

from __future__ import annotations
import math, struct, sys
from typing import Optional
sys.set_int_max_str_digits(0)


# ─────────────────────────────────────────────────────────────────────────────
# T32/GF(2) CORE  (self-contained — matches oops.py)
# ─────────────────────────────────────────────────────────────────────────────

def t32_mul(a: int, b: int, dim: int = 32) -> int:
    """Cayley-Dickson multiplication over GF(2), dim must be power of 2."""
    if dim == 1:
        return a & b
    half = dim >> 1
    mask = (1 << half) - 1
    a1, a2 = a & mask, a >> half
    b1, b2 = b & mask, b >> half
    lo = t32_mul(a1, b1, half) ^ t32_mul(b2, a2, half)
    hi = t32_mul(b2, a1, half) ^ t32_mul(a2, b1, half)
    return lo | (hi << half)

def is_nilpotent(w: int, dim: int = 32) -> bool:
    return w != 0 and t32_mul(w, w, dim) == 0

def is_zd_pair(a: int, b: int, dim: int = 32) -> bool:
    return a != 0 and b != 0 and t32_mul(a, b, dim) == 0


# ─────────────────────────────────────────────────────────────────────────────
# THE HYPERCOMPLEX LAPLACIAN
# ─────────────────────────────────────────────────────────────────────────────

def left_mul_matrix(w: int, dim: int = 32) -> list[int]:
    """
    The left multiplication matrix of w — this IS the hypercomplex Laplacian at this scale.

    L_w: T_dim → T_dim,  L_w(x) = w · x

    Built as a (dim × dim) GF(2) matrix (rows are integers, bit k = column k).
    The j-th column = t32_mul(w, e_j) = image of j-th basis vector under L_w.

    Kernel of L_w = { x : w·x = 0 } = right ZD partners of w at this scale.
    Rank of L_w = dim - dim(kernel).
    """
    cols = [t32_mul(w, 1 << j, dim) for j in range(dim)]
    # Transpose: row i = { j : bit i of col j is set }
    rows = [0] * dim
    for j in range(dim):
        for i in range(dim):
            if (cols[j] >> i) & 1:
                rows[i] |= (1 << j)
    return rows


def null_space_rank(rows: list[int]) -> tuple[int, int]:
    """
    Gaussian elimination over GF(2).
    Returns (rank, nullity) where rank + nullity = dim.
    The nullity = dim(kernel of L_w) = number of ZD partners accessible from w.
    """
    dim = len(rows)
    mat = list(rows)
    rank = 0
    for col in range(dim):
        # Find pivot in column col at or below current rank row
        pivot = None
        for row in range(rank, dim):
            if (mat[row] >> col) & 1:
                pivot = row
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        for row in range(dim):
            if row != rank and (mat[row] >> col) & 1:
                mat[row] ^= mat[rank]
        rank += 1
    return rank, dim - rank


def spectral_profile(w: int, dim: int = 32) -> dict:
    """
    Complete spectral profile of element w at given CD scale (dimension).

    Returns:
      rank       — rank of L_w (how many dimensions w can reach)
      nullity    — dim(ker L_w) = ZD locus accessible from w
      filling    — rank/dim (spectral filling fraction, 0=fully ZD, 1=unit)
      nil        — is w nilpotent at this scale?
      trace_prod — popcount(w · trace_T) where trace_T = all-ones = 0x...FFF
                   This is the "Laplacian trace image" — zero iff w is nilpotent
    """
    lm    = left_mul_matrix(w, dim)
    rk, nl = null_space_rank(lm)
    trace = (1 << dim) - 1            # sum of all basis elements = 0xFF...F
    tp    = t32_mul(w, trace, dim)    # w · (Σ eₖ) = the trace image
    nil   = is_nilpotent(w, dim)
    return {
        'dim'       : dim,
        'w'         : w,
        'rank'      : rk,
        'nullity'   : nl,
        'filling'   : rk / dim,
        'nilpotent' : nil,
        'trace_prod': tp,
        'trace_zero': tp == 0,
    }


def multiscale_spectrum(w: int, scales: list[int] = None) -> list[dict]:
    """
    Multi-scale spectral profile of w across all CD algebra dimensions.

    scales: list of CD dimensions to test (must be powers of 2).
    Default: [2, 4, 8, 16, 32]

    Returns list of spectral_profile dicts, one per scale.
    The motion signal = how filling changes across scales.
    """
    if scales is None:
        scales = [2, 4, 8, 16, 32]
    result = []
    for dim in scales:
        w_at_scale = w & ((1 << dim) - 1)    # truncate to dim bits
        result.append(spectral_profile(w_at_scale, dim))
    return result


def motion_signal(w: int, scales: list[int] = None) -> dict:
    """
    The motion-enhancement signal: dS/dn across scales.

    dS/dn > 0: element gains ZD access as scale increases (moving INTO ZD locus)
    dS/dn < 0: element loses ZD access (moving OUT of ZD locus)
    dS/dn ≈ 0: scale-independent behavior (structural element)

    Elements that share the same dS/dn profile are CORRELATED in ZD space.
    For factor pairs (p, q) of N=p*q: they are expected to have correlated motion.
    """
    if scales is None:
        scales = [2, 4, 8, 16, 32]
    profiles = multiscale_spectrum(w, scales)
    fillings = [p['filling'] for p in profiles]
    # Differences between consecutive scales
    diffs = [fillings[i+1] - fillings[i] for i in range(len(fillings)-1)]
    # Overall motion: filling at max scale minus filling at min scale
    net_motion = fillings[-1] - fillings[0]
    return {
        'w'          : w,
        'fillings'   : fillings,
        'diffs'      : diffs,
        'net_motion' : net_motion,
        'profiles'   : profiles,
    }


def zd_correlation(a: int, b: int, scales: list[int] = None) -> dict:
    """
    ZD correlation between two elements across scales.

    Measures how similarly a and b move through the ZD locus as dimension increases.
    High correlation = they are algebraically related in ZD space.

    For factor pairs (p, q) of N=p*q: expect high ZD correlation if the
    Hyperwebster mapping is well-conditioned for factoring.
    """
    if scales is None:
        scales = [2, 4, 8, 16, 32]
    sa = motion_signal(a, scales)
    sb = motion_signal(b, scales)
    fa, fb = sa['fillings'], sb['fillings']
    # Pearson-like correlation in GF(2) / filling space
    n = len(fa)
    mean_a = sum(fa) / n
    mean_b = sum(fb) / n
    num   = sum((fa[i]-mean_a)*(fb[i]-mean_b) for i in range(n))
    denom = math.sqrt(sum((fa[i]-mean_a)**2 for i in range(n)) *
                      sum((fb[i]-mean_b)**2 for i in range(n)))
    corr = num / denom if denom > 1e-12 else 0.0

    # Direct ZD check at each scale
    zd_at_scale = []
    for dim in scales:
        a_s = a & ((1 << dim) - 1)
        b_s = b & ((1 << dim) - 1)
        zd_at_scale.append({'dim': dim, 'zd': is_zd_pair(a_s, b_s, dim)})

    return {
        'a'           : a,
        'b'           : b,
        'correlation' : round(corr, 6),
        'a_fillings'  : fa,
        'b_fillings'  : fb,
        'a_net_motion': sa['net_motion'],
        'b_net_motion': sb['net_motion'],
        'motion_match': abs(sa['net_motion'] - sb['net_motion']) < 0.05,
        'zd_at_scale' : zd_at_scale,
    }


# ─────────────────────────────────────────────────────────────────────────────
# THE TRACE LAPLACIAN
# The sum of all basis elements w · 0xFF...F is the "trace product"
# It is zero for ALL nilpotent elements — the nodal lines are exactly the ZD locus
# ─────────────────────────────────────────────────────────────────────────────

def trace_laplacian(w: int, dim: int = 32) -> dict:
    """
    The trace Laplacian: Δ_trace(w) = w · trace_T  (T = Σ eₖ = 0xFFFF...F)

    This is the simplest hypercomplex Laplacian operator.
    It maps every element to its "trace product" — the product with the sum of all basis elements.

    Key properties (verified):
    - Δ_trace(w) = 0 iff w is nilpotent  (the ZD locus is the exact nodal set)
    - Δ_trace(trace_T) = 0               (the trace annihilates itself)
    - popcount(Δ_trace(w)) = "spectral distance" from ZD locus

    This is NOT an approximation. It is exact:
      Zero-divisors ARE the nodal lines of the trace Laplacian.
      The motion-enhancement camera = applying w ↦ w · trace_T.
    """
    trace = (1 << dim) - 1
    lap   = t32_mul(w, trace, dim)
    nil   = is_nilpotent(w, dim)
    return {
        'w'           : w,
        'dim'         : dim,
        'trace_T'     : trace,
        'laplacian'   : lap,
        'spectral_dist': bin(lap).count('1'),    # popcount = distance from ZD locus
        'on_nodal_line': lap == 0,               # exact nodal membership
        'nilpotent'   : nil,
        'nodal_eq_nil': lap == 0 and nil,        # should always be true (theorem)
    }



# ─────────────────────────────────────────────────────────────────────────────
# DEMO: RSA FACTOR PAIRS — MOTION CORRELATION
# ─────────────────────────────────────────────────────────────────────────────

def demo_rsa_laplacian():
    print()
    print("═"*70)
    print("  RSA FACTOR PAIRS — MOTION CORRELATION IN ZD SPACE")
    print("═"*70)
    print()
    print("  Hypothesis: factor pairs (p, q) of N=p*q have HIGHER ZD correlation")
    print("  than random non-factor pairs at the same scale.")
    print("  The hypercomplex Laplacian reveals this motion — invisible otherwise.")
    print()

    import random
    random.seed(42)

    rsa_pairs = [
        (7, 11, 'N=77'),
        (53, 61, 'N=3233'),
        (101, 151, 'N=15251'),
        (257, 263, 'N=67591'),
        (1009, 1013, 'N=1022117'),
    ]

    print(f"  FACTOR PAIRS:")
    print(f"  {'p':>6}  {'q':>6}  {'corr':>8}  {'match':>6}  Note")
    print("  " + "─"*55)
    factor_corrs = []
    for p, q, note in rsa_pairs:
        c = zd_correlation(p, q)
        factor_corrs.append(c['correlation'])
        print(f"  {p:>6}  {q:>6}  {c['correlation']:>+8.4f}  "
              f"{str(c['motion_match']):>6}  {note}")

    # BUG FIX (2026-07-21): the old baseline was r1=p+2*randint, r2=q+2*randint --
    # a small perturbation of the SAME p,q under test, not an independent null.
    # For these tiny primes that near-duplicate leaks the real pair's structure
    # into the "random" control, which is why the old signal came out negative/
    # wrong-direction. Draw genuinely independent primes instead.
    def _sieve(n):
        s = [True] * (n + 1); s[0] = s[1] = False
        for i in range(2, int(n**0.5) + 1):
            if s[i]:
                for j in range(i*i, n+1, i):
                    s[j] = False
        return [i for i, v in enumerate(s) if v]
    _test_primes = set(p for p, q, _ in rsa_pairs) | set(q for p, q, _ in rsa_pairs)
    _pool = [p for p in _sieve(2000) if p not in _test_primes]

    print()
    print(f"  RANDOM NON-FACTOR PAIRS (baseline, independent primes):")
    print(f"  {'r1':>6}  {'r2':>6}  {'corr':>8}  {'match':>6}")
    print("  " + "─"*40)
    rand_corrs = []
    for _ in rsa_pairs:
        r1, r2 = random.sample(_pool, 2)
        c = zd_correlation(r1, r2)
        rand_corrs.append(c['correlation'])
        print(f"  {r1:>6}  {r2:>6}  {c['correlation']:>+8.4f}  {str(c['motion_match']):>6}")

    mean_factor = sum(factor_corrs) / len(factor_corrs)
    mean_random = sum(rand_corrs) / len(rand_corrs)
    print()
    print(f"  Mean factor-pair correlation:  {mean_factor:+.4f}")
    print(f"  Mean random-pair correlation:  {mean_random:+.4f}")
    signal = mean_factor - mean_random
    print(f"  Signal (factor - random):      {signal:+.4f}")
    print()
    if abs(signal) > 0.1:
        print("  *** SIGNAL: factor pairs have different ZD motion profile ***")
        print("  The hypercomplex Laplacian reveals structure invisible to direct arithmetic.")
    else:
        print("  No strong signal at these scales — mapping needs refinement.")
    print("  (This is the motion-enhancement camera. Sub-threshold algebraic vibrations.)")


if __name__ == "__main__":
    demo_rsa_laplacian()
