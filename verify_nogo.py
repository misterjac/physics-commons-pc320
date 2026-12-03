"""GHZ friend experiment and sharp context-distance construction; standard library."""

import itertools
from collections import defaultdict
from fractions import Fraction as F
from math import sqrt

SIGNS = list(itertools.product((-1, 1), repeat=3))
SETTINGS = list(itertools.product((0, 1), repeat=3))
ALL_ERASE = (1, 1, 1)


def friend_gate(state, j):
    """Y-basis controlled pointer flip, self-adjoint on system j and memory j."""
    out = [0j] * len(state)
    s, f = 1 << j, 1 << (j + 3)
    for k, amplitude in enumerate(state):
        y = -1j if k & s else 1j
        out[k] += amplitude / 2
        out[k ^ f] += amplitude / 2
        out[k ^ s] += y * amplitude / 2
        out[k ^ s ^ f] -= y * amplitude / 2
    return out


def hadamard(state, j):
    out = [0j] * len(state)
    mask = 1 << j
    for k, amplitude in enumerate(state):
        sign = -1 if k & mask else 1
        out[k & ~mask] += amplitude / sqrt(2)
        out[k | mask] += sign * amplitude / sqrt(2)
    return out


def quantum(setting, phase):
    state = [0j] * 64
    state[0], state[7] = 1 / sqrt(2), phase / sqrt(2)
    for j in range(3):
        state = friend_gate(state, j)
    for j, erase in enumerate(setting):
        if erase:
            state = hadamard(friend_gate(state, j), j)
    counts = defaultdict(float)
    for k, amplitude in enumerate(state):
        outs = tuple(-1 if k & (1 << (j if erase else j + 3)) else 1
                     for j, erase in enumerate(setting))
        counts[outs] += abs(amplitude)**2
    return counts


def parity(word):
    return word[0] * word[1] * word[2]


def signs_law(visibility):
    """Distribution of sigma for the all-erasure coupling."""
    if visibility < F(1, 2):
        boundary = signs_law(F(1, 2))
        return {s: 2 * visibility * boundary[s] + (1 - 2*visibility)/8 for s in SIGNS}
    odd = (1 + visibility) / 2
    return {s: (odd / 3 if s.count(-1) == 1 else
                1 - odd if s == (1, 1, 1) else F(0)) for s in SIGNS}


def hidden(setting, visibility):
    baseline = signs_law(visibility)
    if sum(setting) == 1 and visibility > F(1, 2):
        j = setting.index(1)
        baseline = {s: (1 + s[j]*visibility) / 8 for s in SIGNS}
    observed = defaultdict(F)
    triples = [defaultdict(F) for _ in range(3)]
    for a in SIGNS:
        for sigma, likelihood in baseline.items():
            b = tuple(-a[(j+1) % 3] * a[(j+2) % 3] * sigma[j] for j in range(3))
            o = tuple(b[j] if erase else a[j] for j, erase in enumerate(setting))
            observed[o] += likelihood / 8
            for j, erase in enumerate(setting):
                if erase:
                    triples[j][b[j], a[(j+1) % 3], a[(j+2) % 3]] += likelihood / 8
    return observed, triples


def verify():
    mermin = [parity(b) - sum(b[j]*a[(j+1)%3]*a[(j+2)%3] for j in range(3))
              for a in SIGNS for b in SIGNS]
    assert set(mermin) == {-2, 2}
    qpm = {s: (quantum(s, 1), quantum(s, -1)) for s in SETTINGS}
    print("All 64 deterministic Mermin expressions belong to {-2,+2}.")
    for vis in (F(0), F(1, 4), F(1, 2), F(2, 3), F(3, 4), F(1)):
        tables = {s: hidden(s, vis) for s in SETTINGS}
        for s, (observed, _) in tables.items():
            plus, minus = qpm[s]
            for o in SIGNS:
                born = ((1+float(vis))*plus[o] + (1-float(vis))*minus[o])/2
                assert abs(float(observed[o])-born) < 2e-15
        score = sum(parity(o)*v for o,v in tables[ALL_ERASE][0].items())
        outside = tables[ALL_ERASE][1]
        distances = []
        for j in range(3):
            mixed = tuple(int(k == j) for k in range(3))
            observed, triples = tables[mixed]
            score -= sum(parity(o)*v for o,v in observed.items())
            distances.append(sum(abs(triples[j][o]-outside[j][o]) for o in SIGNS)/2)
        assert score == 4*vis
        assert sum(distances) == max(F(0), 2*vis-1)
        print(f"V={str(vis):>3}  M={str(score):>3}  individual TV={distances[0]}"
              f"  total TV={sum(distances)}  eight observable tables matched")


if __name__ == "__main__":
    verify()
