"""R35 signed component-cell symbol on unit Fourier markers."""
import sympy as sp


def product(*matrices):
    result = matrices[0]
    for matrix in matrices[1:]:
        result = (result * matrix).applyfunc(sp.expand)
    return result


# Direct parity-cell evaluation of the pinned R35.0–2 block. A shift
# on even/odd coarse counts squares to the component marker. The
# address sign changes both component markers to their negatives.
I2 = sp.eye(2)
H = sp.diag(1, -1)
K = sp.Matrix([[0, 1], [1, 0]])
P, Q = (I2 + H)/2, (I2 - H)/2
I16 = sp.eye(16)


def signed_block(s, t):
    component_x = sp.Matrix([[0, -s], [1, 0]])
    component_y = sp.Matrix([[0, -t], [1, 0]])
    kron = sp.kronecker_product
    X = kron(component_x, I2, I2, H)
    Y = kron(I2, component_y, I2, K)
    Ps, Qs = kron(I2, I2, P, I2), kron(I2, I2, Q, I2)
    Cs = kron(I2, I2, H + K, I2)

    def covariant(A):
        return I16 + product(Ps + product(A.conjugate().T, Qs),
                             Cs, A - I16)/2

    one = product(covariant(Y), covariant(X))
    return -product(one, one)
