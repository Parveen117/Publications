"""Optional independent Galerkin check for H264 and H265. No formal error bound.

Uses Gaussian quadrature, the kinetic energy form and a numerical ODE
solver. No radial polynomial trial coefficients or fitted input data.
"""
import numpy as np
import scipy.sparse as sparse
from scipy.integrate import solve_ivp
from scipy.special import roots_laguerre


def basis_blocks(size, cap, z, t, w, weights):
    """Sample functions and gradients with the quadrature weights absorbed."""
    basis, stiffness = [], []
    for k in range(cap+1):
        u = np.sqrt(weights)*w**k
        u /= np.linalg.norm(u)
        # Differentiate the physical function, including exp(-z), with
        # the quadrature factors restored after taking its derivative.
        values = [u]
        slopes = [(k*t/w**2-1)*u]
        for _ in range(1, size):
            v = z*values[-1]
            dv = values[-1] + z*slopes[-1]
            for _ in range(2):
                for p, dp in zip(values, slopes, strict=True):
                    coeff = p@v
                    v -= coeff*p
                    dv -= coeff*dp
            length = np.linalg.norm(v)
            values.append(v/length)
            slopes.append(dv/length)
        y = np.stack(values, axis=-1)
        dy = np.stack(slopes, axis=-1)
        if not np.allclose(y.T@y, np.eye(size), rtol=0, atol=1e-10):
            raise ArithmeticError("basis lost orthogonality")
        stiffness.append((dy.T*w**2)@dy + (y.T*(k*k/w**2))@y)
        basis.append(y)
    return basis, sparse.block_diag(stiffness, format="csr")/10


def potential(basis, t, w, neutral):
    blocks = [[None]*len(basis) for _ in basis]
    for k, y in enumerate(basis):
        energy = 2*k + (1 if neutral else 0.5)
        blocks[k][k] = sparse.csr_matrix(energy*(y.T*t)@y)
        if k:
            ladder = k if neutral else np.sqrt(2*k*(2*k-1))/2
            block = sparse.csr_matrix(-ladder*(y.T*w)@basis[k-1])
            blocks[k][k-1], blocks[k-1][k] = block, block.T
    return sparse.bmat(blocks, format="csr")


def compare():
    nodes, weights = roots_laguerre(100)
    z = nodes/2
    t = z+1
    w = np.sqrt(z*(z+2))
    last = {}
    for size, cap in ((8, 7), (16, 10), (24, 14), (32, 18)):
        basis, kinetic = basis_blocks(size, cap, z, t, w, weights)
        for neutral in (False, True):
            field = potential(basis, t, w, neutral)
            initial = np.zeros(size*(cap+1), dtype=complex)
            initial[0] = 1
            result = solve_ivp(lambda r, u: -1j*((kinetic@u)/r + field@u),
                               (1., 1.1), initial, method="DOP853",
                               rtol=1e-11, atol=1e-13)
            if not result.success:
                raise ArithmeticError(result.message)
            p = (abs(result.y[:, -1].reshape(cap+1, size))**2).sum(axis=1)
            if abs(p.sum()-1) > 1e-9:
                raise ArithmeticError("norm drift")
            pair, mm = p[1], (1-p@p)/2
            if neutral:
                inside = 0.01270 < pair < 0.01507 and 0.01253 < mm < 0.01592
            else:
                inside = 0.00669 < pair < 0.00739 and 0.00664 < mm < 0.00768
            if not inside:
                raise ArithmeticError("outside the chapter bounds")
            label = "neutral" if neutral else "marked"
            estimate = np.array([pair, mm])
            if size == 32 and np.max(abs(estimate-last[label])) >= 1e-9:
                raise ArithmeticError("last two cutoffs disagree")
            last[label] = estimate
            print(f"{label} size={size} k_max={cap} P2={pair:.11f} P--={mm:.11f}")


if __name__ == "__main__":
    compare()
