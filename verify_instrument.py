"""Global Choi-matrix optimization for an arbitrary calibrated flash instrument."""
from fractions import Fraction
import warnings

import cvxpy as cp
import numpy as np
from scipy.optimize import minimize


def trace_output(matrix, dimension):
    """Unnormalized Choi ordering is input index first, output index second."""
    return cp.bmat([[sum(matrix[i*dimension+k, j*dimension+k] for k in range(dimension))
                     for j in range(dimension)] for i in range(dimension)])


def choi_optimum(calibration):
    outcomes, dim = calibration.shape
    size = dim * dim
    # Conjugation preserves this real input problem. Averaging a solution with its
    # conjugate permits real symmetric Choi matrices without changing the optimum.
    maps = [cp.Variable((size, size), symmetric=True) for _ in range(outcomes)]
    omega = np.eye(dim).reshape(size)
    ideal = np.outer(omega, omega)
    difference = sum(maps) - ideal
    witness = cp.Variable((size, size), symmetric=True)
    distance = cp.Variable(nonneg=True)
    constraints = [trace_output(sum(maps), dim) == np.eye(dim),
                   witness >> 0, witness - difference >> 0,
                   distance * np.eye(dim) - trace_output(witness, dim) >> 0]
    for y, matrix in enumerate(maps):
        constraints += [matrix >> 0, cp.diag(trace_output(matrix, dim)) == calibration[y]]
    problem = cp.Problem(cp.Minimize(distance), constraints)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore', message='Solution may be inaccurate')
        problem.solve(solver='CLARABEL', tol_gap_abs=1e-8, tol_feas=1e-8)
    assert problem.status in ('optimal', 'optimal_inaccurate'), problem.status
    assert max(np.max(c.violation()) for c in constraints) < 3e-7
    return float(distance.value)


def root_hull(calibration):
    gram = np.sqrt(calibration).T @ np.sqrt(calibration)
    dim = calibration.shape[1]
    result = minimize(lambda w: w @ gram @ w, np.full(dim, 1 / dim),
                      jac=lambda w: 2 * gram @ w, bounds=[(0, 1)] * dim,
                      constraints={'type': 'eq', 'fun': lambda w: w.sum() - 1},
                      method='SLSQP', options={'ftol': 1e-14})
    assert result.success, result.message
    weights = result.x
    values = gram @ weights
    assert min(values) >= result.fun - 1e-7
    # Optimality witness is a binary interference test on the tagged input.
    loss_matrix = np.sqrt(weights[:, None] * weights[None, :]) * (1 - gram)
    assert abs(np.linalg.eigvalsh(loss_matrix)[-1] - (1 - result.fun)) < 1e-8
    return 1 - result.fun


def verify():
    e = 0.01
    examples = [
        ('perfect qubit', np.eye(2), 0.5),
        ('binary, 1 percent error', np.array([[1-e, e], [e, 1-e]]),
         0.5 - np.sqrt(e * (1-e))),
        ('same output law', np.array([[0.3, 0.3], [0.7, 0.7]]), 0),
        ('asymmetric qutrit', np.array([[1, 0, 9/25], [0, 1, 0], [0, 0, 16/25]]),
         float(Fraction(5, 9))),
        ('asymmetric positive', np.array([[0.8, 0.1, 0.2], [0.1, 0.7, 0.35],
                                          [0.1, 0.2, 0.45]]), None),
    ]
    for name, calibration, target in examples:
        analytic = root_hull(calibration)
        direct = choi_optimum(calibration)
        assert abs(analytic - direct) < 3e-6, (name, analytic, direct)
        if target is not None:
            assert abs(analytic - target) < 1e-8
        print(f'{name:25s} hull {analytic:.8f}  full Choi optimization {direct:.7f}')
    weights = [Fraction(5, 18), Fraction(4, 9), Fraction(5, 18)]
    middle = weights[1]
    exact_norm = (weights[0] + Fraction(3, 5) * weights[2])**2 + middle**2
    exact_norm += (Fraction(4, 5) * weights[2])**2
    assert sum(weights) == 1 and exact_norm == Fraction(4, 9)
    print('Exact qutrit minimum hull norm squared = 4/9, channel disturbance = 5/9.')
    print('Five unrestricted Choi optimizations and interference witnesses passed.')


if __name__ == '__main__':
    verify()
