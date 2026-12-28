"""Exact body-frequency controls for H238's common positive oscillator band."""

import sympy as sp


def verify_threshold():
    eye = sp.eye(2)
    J = sp.Matrix([[0, -1], [1, 0]])
    r, x = sp.symbols("r x", real=True, nonzero=True)
    S = sp.Matrix([[r, x], [x, (1+x**2)/r]])

    def zero(mat):
        entries = list(mat) if isinstance(mat, sp.MatrixBase) else [mat]
        assert all(sp.factor(entry) == 0 for entry in entries), mat

    for k in (-2, 2):
        for q in range(-4, 5):
            drift = sp.I*q*eye + k*J
            Q = -J*drift
            zero(Q - Q.H)
            zero(drift.H*S.inv()*drift - Q*S*Q)
            for sigma in (-1, 1):
                h = sp.Matrix([1, -sp.I*sigma])
                zero(Q*h - (k+sigma*q)*h)
            if abs(q) < abs(k):
                width = sp.sign(k)*Q
                zero(width*S*width - Q*S*Q)
                zero(sp.trace(width*S) - abs(k)*sp.trace(S))
                zero((width*S).det() - (k*k - q*q))
                assert width.is_positive_definite
            elif abs(q) == abs(k):
                assert Q.det() == 0 and Q.rank() == 1
                zero(Q * sp.Matrix([1, sp.I*sp.Rational(q, k)]))
            else:
                # For |q|>|k|, sign(Q)=-i sign(q) J.
                sign_q = -sp.I * sp.sign(q)*J
                width = sign_q*Q
                assert width.is_positive_definite
                zero(width*width - Q*Q)
                zero(sign_q*S*sign_q-S.inv())
                control = S.subs({r: 2, x: 0})
                assert width*control*width != Q*control*Q
    print("H238 exact: complete low blocks preserve a common positive width,")
    print("edge zero modes and high-block incompatibility pass.")


if __name__ == "__main__":
    verify_threshold()
