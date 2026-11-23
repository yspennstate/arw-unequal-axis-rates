"""Exact rational check of the excursion comparison on small tori.

For the walk on the n x n torus that steps +-e1 with probability h/2 each and
+-e2 with probability (1-h)/2 each, compute P_0(T_y < T_0^+) for every target y
and compare it with the same quantity for the simple walk (h = 1/2).  The ratio
should be at least 2 min(h, 1-h), as Lemma 3.1 states.  The proof of the
lemma does not use this computation.
"""
from fractions import Fraction as Q
from itertools import product

def hitting_probability(n, horizontal, target):
    origin = (0, 0)
    unknown = [v for v in product(range(n), repeat=2) if v not in (origin, target)]
    index = {v: i for i, v in enumerate(unknown)}

    def neighbors(v):
        x, y = v
        for dx, dy, probability in [(1, 0, horizontal), (-1, 0, horizontal),
                                    (0, 1, 1 - horizontal), (0, -1, 1 - horizontal)]:
            yield ((x + dx) % n, (y + dy) % n), probability / 2

    # Boundary values are h(origin)=0 and h(target)=1.
    size = len(unknown)
    rows = [[Q(0) for _ in range(size + 1)] for _ in unknown]
    for i, v in enumerate(unknown):
        rows[i][i] = 1
        for w, probability in neighbors(v):
            if w == target:
                rows[i][-1] += probability
            elif w in index:
                rows[i][index[w]] -= probability
    for i in range(size):
        pivot = rows[i][i]
        assert pivot
        rows[i] = [Q(z) / pivot for z in rows[i]]
        for j in range(size):
            if i != j and rows[j][i]:
                factor = rows[j][i]
                rows[j] = [a - factor * b for a, b in zip(rows[j], rows[i])]
    values = {v: rows[i][-1] for v, i in index.items()}
    values.update({origin: Q(0), target: Q(1)})
    assert all(values[v] == sum(p * values[w] for w, p in neighbors(v)) for v in unknown)
    return sum(p * values[w] for w, p in neighbors(origin))


def torus_check():
    for n in (3, 4):
        targets = [v for v in product(range(n), repeat=2) if v != (0, 0)]
        reference = {v: hitting_probability(n, Q(1, 2), v) for v in targets}
        for horizontal in (Q(1, 5), Q(1, 50), Q(4, 5)):
            ratios = [hitting_probability(n, horizontal, v) / reference[v] for v in targets]
            factor = 2 * min(horizontal, 1 - horizontal)
            assert min(ratios) >= factor
            print(f'n={n} horizontal={horizontal} targets={len(targets)} '
                  f'minimum ratio={min(ratios)} comparison factor={factor}')


if __name__ == '__main__':
    torus_check()
