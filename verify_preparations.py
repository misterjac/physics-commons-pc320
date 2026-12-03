"""Sharp preparation-dependence cost for two hidden qubit events."""
import numpy as np
from scipy.optimize import linprog


def interval(a, b, state):
    return abs((a + b) @ state) - 1, 1 - abs((a - b) @ state)


def distribution(a, b, state, correlation):
    return np.array([(1 + s * (a @ state) + t * (b @ state) + s*t*correlation) / 4
                     for s in (-1, 1) for t in (-1, 1)])


def unit(x):
    return x / np.linalg.norm(x) if np.linalg.norm(x) > 1e-14 else np.array([0., 0., 1.])


def check(name, a, b):
    lower = np.linalg.norm(a + b) - 1
    upper = 1 - np.linalg.norm(a - b)
    predicted = max(0, lower - upper) / 2
    directions = [unit(a+b), -unit(a+b), unit(a-b), -unit(a-b)]
    # For equal antipodal mixtures the TV distance is 1/4 times the absolute
    # difference of the two sums of individual correlations.
    contrast = np.array([0.25, 0.25, -0.25, -0.25])
    constraints = np.column_stack((np.stack((contrast, -contrast)), [-1, -1]))
    solution = linprog([0, 0, 0, 0, 1], A_ub=constraints, b_ub=[0, 0],
                       bounds=[interval(a, b, r) for r in directions] + [(0, None)])
    assert solution.success and abs(solution.fun - predicted) < 1e-9
    rng = np.random.default_rng(320)
    center = (lower + upper) / 2

    def joint(state):
        lo, hi = interval(a, b, state)
        result = distribution(a, b, state, np.clip(center, lo, hi))
        assert np.min(result) >= -1e-14 and abs(result.sum()-1) < 1e-14
        assert abs(sum(result[2:]) - (1 + a @ state) / 2) < 1e-14
        assert abs(result[1] + result[3] - (1 + b @ state) / 2) < 1e-14
        return result

    for _ in range(150):
        mean = rng.uniform() * unit(rng.normal(size=3))
        # Two arbitrary chords of the Bloch sphere through the given mean.
        ensembles = []
        for _ in range(2):
            axis = unit(rng.normal(size=3))
            center_position = axis @ mean
            radius = np.sqrt(1 - mean @ mean + center_position**2)
            steps = [-center_position-radius, -center_position+radius]
            left_weight = steps[1] / (steps[1] - steps[0])
            ensembles.append(left_weight * joint(mean + steps[0]*axis)
                             + (1-left_weight) * joint(mean + steps[1]*axis))
        assert np.abs(ensembles[0]-ensembles[1]).sum()/2 <= predicted + 1e-12
    print(f'{name:26s} analytic {predicted:.9f}  extremal preparation LP {solution.fun:.9f}')


if __name__ == '__main__':
    z, x = np.eye(3)[[2, 0]]
    check('orthogonal sharp', z, x)
    check('same sharp pointer', z, z)
    check('opposite sharp labels', z, -z)
    check('angle 30 degrees', z, z*np.cos(np.pi/6) + x*np.sin(np.pi/6))
    check('orthogonal sharpness .7', .7*z, .7*x)
    check('unequal partial sharpness', .97*z, .81*x)
    print('All four-outcome marginals and 900 pairs of equivalent preparations checked.')
