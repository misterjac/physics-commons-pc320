"""Verify compound-state and meter certificates using Hermitian qubit matrices."""

import itertools
import math


ZERO = (0, 0, 0, 0)
IDENTITY = (1, 0, 0, 0)


def total(ops):
    out = list(ZERO)
    for op in ops:
        for i, t in enumerate(op):
            out[i] += t
    return tuple(out)


def times(op, weight):
    return tuple(x * weight for x in op)


def close(op, other, tol=1e-11):
    return max(abs(x-y) for x, y in zip(op, other)) < tol


def eigs(op):
    radius = math.hypot(*op[1:])
    return op[0] - radius, op[0] + radius


def letters(m):
    return itertools.product((-1, 1), repeat=m)


def compound(etas):
    m = len(etas)
    return {s: times((1, *(tuple(e*v for e, v in zip(etas, s)) + (0,)*(3-m))),
                     2**(-m-1)) for s in letters(m)}


def marginal(table, j, s):
    return total(op for bits, op in table.items() if bits[j] == s)


def compound_checks():
    eta = 2/3
    for m in (2, 3):
        table = compound([eta]*m)
        floor = min(eigs(op)[0] for op in table.values())
        assert close(total(table.values()), times(IDENTITY, .5))
        for j in range(m):
            for s in (-1, 1):
                goal = [.25, 0, 0, 0]
                goal[j+1] = s * eta / 4
                assert close(marginal(table, j, s), goal)
        if m == 2:
            assert floor > 0
        else:
            # The analytic dual score is the certificate for *all* tables.
            assert floor < 0 and eta > 1/math.sqrt(m)
        best = compound([min(eta, 1/math.sqrt(m))]*m)
        assert min(eigs(op)[0] for op in best.values()) >= -1e-14
        dist = 0.0
        for j in range(m):
            for s in (-1, 1):
                diff = total((marginal(table, j, s), times(marginal(best, j, s), -1)))
                dist += sum(abs(e) for e in eigs(diff))/(2*m)
        assert abs(dist - max(0, eta-1/math.sqrt(m))/2) < 1e-12
        print(f"{m} axes at eta=2/3: attainable distance {dist:.9f}, "
              f"table score bound {1/math.sqrt(m):.9f}, observed {eta:.9f}")


def add(table, bits, op):
    table[bits] = total((table.get(bits, ZERO), op))


def twirled_outcomes(m, eta):
    t = 1 - 2/m
    table = {}
    if eta > t:
        d = (1-eta**2)/(1-t*t)
        dp = t*t*d/(eta*eta)
    else:
        d = dp = 1.0
    for sign in (-1, 1):
        # diag(u,v) in the X basis equals (u+v)I/2+(u-v)X/2.
        c, cp = 1-d, 1-dp
        consensus = ((c+cp)/4, (c-cp)/4, 0, sign*math.sqrt(c*cp)/2)
        if eta > t:
            offdiag = math.sqrt(d*dp)
        else:
            offdiag = eta/t if t else 0
        dissent = ((d+dp)/4, (d-dp)/4, 0, sign*offdiag/2)
        add(table, (sign,)*m, consensus)
        for idx in range(m):
            bits = tuple(-sign if k == idx else sign for k in range(m))
            add(table, bits, times(dissent, 1/m))
    return table


def mixed_optimum(m, eta):
    # A conditional classical sampler for each eigenstate, combined as diagonal effects.
    table = {}
    expected_wrong = m*(1-eta)/2
    lo = math.floor(expected_wrong)
    for wrong, weight in ((lo, lo+1-expected_wrong), (lo+1, expected_wrong-lo)):
        if not weight:
            continue
        prob = weight / math.comb(m, wrong)
        for z in (-1, 1):
            proj = times((1, 0, 0, z), prob/2)
            for errors in itertools.combinations(range(m), wrong):
                add(table, tuple(-z if j in errors else z for j in range(m)), proj)
    return table


def check_joint(table, m, eta):
    assert close(total(table.values()), IDENTITY)
    assert min(eigs(op)[0] for op in table.values()) >= -1e-13
    for j in range(m):
        for sign in (-1, 1):
            assert close(marginal(table, j, sign), (.5, 0, 0, sign*eta/2))
    return total(op for bits, op in table.items() if len(set(bits)) > 1)


def meter_checks():
    for m in (2, 3, 4, 8):
        t = 1 - 2/m
        for eta in (0, t, .45, .8, .97, 1.0):
            effect = check_joint(twirled_outcomes(m, eta), m, eta)
            bound = min(1.0, (1-eta**2)/(1-t*t))
            assert abs(eigs(effect)[1] - bound) < 1e-11
            mixed = check_joint(mixed_optimum(m, eta), m, eta)
            mixed_bound = min(1.0, m*(1-eta)/2)
            assert abs(mixed[0] - mixed_bound) < 1e-11
            if eta == .8:
                print(f"{m} meters, eta={eta}: worst-input disagreement {bound:.6f}, "
                      f"mixed-input disagreement {mixed_bound:.6f}")
    print("All 24 cases have positive outcome matrices and every calibrated marginal.")


if __name__ == "__main__":
    compound_checks()
    meter_checks()
