"""EFE-17. Universal spatial spectrum rule, sign averages and error controls."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

import sympy as s

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from compass import ETA, E, PLANES, pack, wedge


def run():
    counts = Counter()

    def check(key, condition):
        if not condition:
            raise ArithmeticError((key, counts[key]))
        counts[key] += 1

    def equal(key, a, b):
        check(key, (a-b).applyfunc(s.expand).is_zero_matrix is True)

    def triad_block(H, frame):
        pack(H)  # check pair symmetry and algebraic Bianchi
        equal("orthonormal", frame.T*ETA*frame, ETA)
        W = s.Matrix.hstack(*(wedge(frame[:, i], frame[:, j]) for i, j in PLANES))
        return W.T*H*W

    e0, e1, e2, e3 = [E[:, i] for i in range(4)]
    x, y, z, u, v, w = s.symbols("x y z u v w", real=True)
    H = s.diag(w, (u-3*x)/2, (v-3*y)/2, x, y, z)
    mean = []
    controls = []
    for h in (0, 1, 2):
        c, d = s.sqrt(1+h), s.sqrt(h)
        avg = s.zeros(4)
        obs = 0
        for sign in (-1, 1):
            n = c*e0+sign*d*e1
            frame = s.Matrix.hstack(n, sign*d*e0+c*e1, e2, e3)
            B = triad_block(H, frame)
            equal("pair_segment", B, s.diag(x+h*(u-x)/2, y+h*(v-y)/2, z))
            avg += n*n.T/2
            B0 = B.subs({x: -1, y: 1, z: 0, u: 1, v: -1})
            check("fixed_trace", s.trace(B0) == 0)
            obs += s.trace(B0**2)/2
        mean.append(avg)
        controls.append(obs)
    equal("midpoint", 2*mean[1], mean[0]+mean[2])
    check("rejection", controls == [2, 0, 2])
    check("rejection", abs(2*controls[1]-controls[0]-controls[2])/4 == 1)
    check("rejection", max(abs(t-1) for t in controls) == 1)
    # An anisotropic block invisible in a single diagonal reading.
    D = s.zeros(6)
    D[3, 4] = D[4, 3] = 1
    B = triad_block(D, E)
    check("off_diagonal", B.diagonal() == s.zeros(1, 3) and s.trace(B*B) == 2)

    # Vary the direction while keeping the boost magnitude fixed.
    r = s.Symbol("r", real=True)
    H = s.diag(x-2*z, v-2*z, u-2*z, z, z, z)
    avg = s.zeros(4)
    for i, j in product((-1, 1), repeat=2):
        a, b = i*s.sqrt(1-r), j*s.sqrt(r)
        direction, other = a*e2+b*e3, -b*e2+a*e3
        n = s.sqrt(2)*e0+direction
        # Spatial columns e1, boosted direction, other in positive order.
        frame = s.Matrix.hstack(n, e1, e0+s.sqrt(2)*direction, other)
        B = triad_block(H, frame)
        equal("angular", B, s.diag(x, z, (1-r)*u+r*v))
        avg += n*n.T/4
    equal("angular", avg, (1-r)*avg.subs(r, 0)+r*avg.subs(r, 1))
    # Interpolate four symmetric corner values against the endpoint line.
    values = s.Matrix([x, y, z, w])
    line = s.Matrix([x+(w-x)*i/3 for i in range(4)])
    second = s.Matrix([[1, -2, 1, 0], [0, 1, -2, 1]])
    inverse = s.Matrix([[-2, -1], [-1, -2]])/3
    equal("stability", inverse*second*values, (values-line)[1:3, :])
    check("stability", [sum(map(abs, inverse.row(i))) for i in range(2)] == [1, 1])
    # Error amplification from the two pair-diagonal midpoints on each face.
    corner_map = 2*inverse*s.Matrix([[1, -1, 0, 0], [0, 0, 1, -1]])
    face_norm = max(sum(map(abs, corner_map.row(i))) for i in range(2))
    check("stability", face_norm == 4)
    midpoint_error = s.Rational(2)
    axis = face_norm*midpoint_error + 3*midpoint_error/(1-s.Rational(1, 2))
    angular = face_norm*midpoint_error + 3*midpoint_error
    # The multi-affine interpolant of the line depends on the sum only.
    weights = (u, v, r)
    interp = sum(line[sum(bits)]*s.prod(t if bit else 1-t for t, bit in zip(weights, bits))
                 for bits in product((0, 1), repeat=3))
    check("stability", s.expand(interp-x-(w-x)*sum(weights)/3) == 0)
    return {"checks": sum(counts.values()), "groups": dict(counts),
            "trace_square_ray": list(map(int, controls)), "ray_minimax_error": 1,
            "sufficient_constants": {"bounded_axis": int(axis), "angular": int(angular)}}


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2, sort_keys=True))
