"""Generate six CSV tables for a fixed sample of one million prime gaps."""
import argparse
import math
from pathlib import Path

import numpy as np


def sieve(limit):
    prime = np.ones(limit + 1, dtype=bool)
    prime[:2] = False
    for j in range(2, math.isqrt(limit) + 1):
        if prime[j]:
            prime[j*j::j] = False
    return np.flatnonzero(prime)


def psi_function(primes):
    """Build a lookup for psi(x) on [0, primes[-1]] from a complete prime prefix."""
    limit = int(primes[-1])
    events = [primes]
    weights = [np.log(primes)]
    for p in primes[primes <= math.isqrt(limit)]:
        power = int(p)**2
        terms = []
        while power <= limit:
            terms.append(power)
            power *= int(p)
        events.append(np.array(terms, dtype=np.int64))
        weights.append(np.full(len(terms), np.log(p)))
    events = np.concatenate(events)
    order = np.argsort(events)
    events = events[order]
    sums = np.r_[0.0, np.cumsum(np.concatenate(weights)[order])]

    def psi(x):
        return sums[np.searchsorted(events, x, side="right")]

    return psi


def mu_phi(n):
    """Return the Möbius function and Euler totient for a positive integer."""
    x, mu, phi = n, 1, n
    j = 2
    while j*j <= x:
        if x % j == 0:
            phi = phi // j * (j-1)
            x //= j
            mu = -mu
            if x % j == 0:
                mu = 0
                while x % j == 0:
                    x //= j
        j += 1
    if x > 1:
        phi = phi // x * (x-1)
        mu = -mu
    return mu, phi


def periods(p):
    # The same primes contribute to every period, all coprime to the period.
    sample = p[p > 512]
    for b in range(2, 513):
        counts = np.bincount(sample % b, minlength=b)
        z = np.dot(counts, np.exp(2j * np.pi * np.arange(b) / b)) / len(sample)
        mu, phi = mu_phi(b)
        yield b, z.real, z.imag, abs(z), mu, phi, mu / phi


def transitions(gaps):
    # Start at 5, so every prime in each triple is coprime to 6.
    a, b = gaps[2:-1] % 6, gaps[3:] % 6
    for r in (0, 2, 4):
        for s in (0, 2, 4):
            yield r, s, np.count_nonzero((a == r) & (b == s))


def scales(p, gaps, endpoint):
    idx = np.searchsorted(p, np.geomspace(2, endpoint, 130))
    for lo, hi in zip(idx[:-1], idx[1:]):
        if hi > lo:
            v = gaps[lo:hi]
            yield (p[lo], p[hi-1], hi-lo, np.exp(np.mean(np.log(p[lo:hi]))),
                   v.mean(), np.median(v), np.quantile(v, .95), v.max())


def save(path, header, arrays, fmt):
    with path.open("w", encoding="utf-8", newline="") as stream:
        stream.write(header + "\n")
        for start in range(0, len(arrays[0]), 25_000):
            batch = np.column_stack([a[start:start+25_000] for a in arrays])
            np.savetxt(stream, batch, delimiter=",", fmt=fmt)


def reproduce(out):
    out.mkdir(parents=True, exist_ok=True)
    primes = sieve(16_000_000)[:1_000_001]
    if len(primes) != 1_000_001 or primes[-1] != 15_485_867:
        raise RuntimeError("Unexpected prime prefix")
    p, pn = primes[:-1], primes[1:]
    gap = pn - p
    psi = psi_function(primes)
    pp = psi(p)
    save(out / "prime_gaps.csv",
         "index,prime,next_prime,gap,gap_over_ln_prime,ln_next_over_prime,"
         "next_over_prime,psi_at_prime,psi_error_over_sqrt_prime",
         [np.arange(1, len(p)+1), p, pn, gap, gap/np.log(p), np.log1p(gap/p),
          pn/p, pp, (pp-p)/np.sqrt(p)], ["%d"]*4 + ["%.17g"]*5)

    count = np.bincount(gap)
    g = np.flatnonzero(count)
    save(out / "gap_frequencies.csv", "gap,count,fraction",
         [g, count[g], count[g]/len(gap)], ["%d", "%d", "%.17g"])
    save(out / "period_response.csv",
         "period,real,imaginary,magnitude,mobius,totient,uniform_reference",
         np.array(list(periods(p))).T,
         ["%d", "%.17g", "%.17g", "%.17g", "%d", "%d", "%.17g"])
    save(out / "adjacent_gap_classes.csv", "current_gap_mod6,next_gap_mod6,count",
         np.array(list(transitions(gap))).T, ["%d"]*3)

    x = np.unique(np.geomspace(2, primes[-1], 40_000).astype(np.int64))
    y = psi(x)
    save(out / "common_period_discrepancy.csv",
         "x,psi,psi_minus_x,psi_error_over_sqrt_x",
         [x, y, y-x, (y-x)/np.sqrt(x)], ["%d"] + ["%.17g"]*3)
    save(out / "scale_summary.csv",
         "first_prime,last_prime,count,geometric_mean_prime,mean_gap,median_gap,q95_gap,max_gap",
         np.array(list(scales(p, gap, primes[-1]))).T,
         ["%d"]*3 + ["%.17g"]*4 + ["%d"])
    print("Saved", len(gap), "gaps to", out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", default=Path("prime-analysis"))
    reproduce(parser.parse_args().output)
