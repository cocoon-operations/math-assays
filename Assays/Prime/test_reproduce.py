"""Independent small examples for the prime measurements."""
import math
import unittest

import numpy as np

from reproduce import mu_phi, psi_function, sieve, transitions


class PrimeTests(unittest.TestCase):
    def test_prime_prefix(self):
        np.testing.assert_array_equal(sieve(29), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])

    def test_prime_power_steps(self):
        # psi(k) equals log(lcm(1, ..., k)) on positive integers.
        psi = psi_function(sieve(101))
        lcm = 1
        for k in range(1, 102):
            lcm = math.lcm(lcm, k)
            self.assertAlmostEqual(psi(k), math.log(lcm), places=11)

    def test_reference(self):
        # Enumerate the reduced residues directly, without factoring the period.
        for b in range(2, 513):
            mu, phi = mu_phi(b)
            residues = [r for r in range(b) if math.gcd(r, b) == 1]
            self.assertEqual(len(residues), phi)
            z = np.exp(2j * np.pi * np.array(residues) / b).mean()
            self.assertLess(abs(z - mu/phi), 1e-12)

    def test_triplets(self):
        primes = sieve(10_000)
        counts = {(a, b): n for a, b, n in transitions(np.diff(primes))}
        self.assertEqual(sum(counts.values()), len(primes) - 4)
        self.assertEqual(counts[2, 2], 0)
        self.assertEqual(counts[4, 4], 0)


if __name__ == "__main__":
    unittest.main()
