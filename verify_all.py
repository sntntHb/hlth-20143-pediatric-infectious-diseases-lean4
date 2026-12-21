import random
from fractions import Fraction
rng = random.Random(20143)
for _ in range(5000):
    I = Fraction(rng.randint(10, 500), 1); e = Fraction(rng.randint(50, 99), 100)
    p1 = Fraction(rng.randint(30, 70), 100); p2 = p1 + Fraction(rng.randint(1, 29), 100)
    assert I * (1 - e * p1) - I * (1 - e * p2) == I * e * (p2 - p1) > 0
    V = Fraction(rng.randint(50, 1000), 1); s1 = Fraction(rng.randint(40, 70), 100); s2 = s1 + Fraction(rng.randint(1, 29), 100)
    assert V * (1 - s1) - V * (1 - s2) == V * (s2 - s1) > 0
assert 1000 * (1 - Fraction(3, 5)) - 1000 * (1 - Fraction(9, 10)) == 300
print("HLTH-20143 VERIFY_ALL_PASS (5000 trials)")
