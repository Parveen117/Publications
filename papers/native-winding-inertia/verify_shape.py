"""H262. Quantized transverse shape, pair channel and finite residual bound."""
import sympy as s
from certificate import replay, require, zero, rejects

t = s.Symbol("t", positive=True)
w = s.sqrt(t*t-1)
j = s.Symbol("j", integer=True, nonnegative=True)
half = s.Rational(1, 2)
kappa = s.Rational(1, 10)


def lift_variation():
    u, v, x, y, f, g, n = s.symbols("u v x y f g n", real=True, nonzero=True)
    J = s.Matrix([[0, -1], [1, 0]])
    H = s.Matrix([[u, v], [v, -u]])
    X = s.Matrix([[x, y], [y, -x]])
    z = s.Matrix([f, g])
    zero(s.trace(H*(H*X-X*H)), "kinetic variation commutator")
    zero(s.trace(H*X)/2-u*x-v*y, "lift pairing")
    lifted_b = -J*z/(s.sqrt(2)*n)
    variation = -s.pi*n*n*(lifted_b.T*X*lifted_b)[0]
    zero(variation - s.pi*((f*f-g*g)*x+2*f*g*y)/2, "source shape derivative")


def oscillator():
    # Use the commutative symbol for symmetrically ordered quadratics.
    ab, ad, z = s.symbols("a ad z", nonzero=True)
    q, p = (ab+ad)/s.sqrt(2), (ab-ad)/(s.I*s.sqrt(2))
    for sign in (-1, 1):
        cos, sin = (z+1/z)/2, (z-1/z)/(2*s.I)
        anis = cos*(q*q-p*p)-2*sign*sin*q*p
        zero(anis-z**sign*ab**2-z**(-sign)*ad**2, "pair phases")
        # Rotation generator acts on the full interaction symbol.
        generator = z*s.diff(anis,z) + sign*(ad*s.diff(anis,ad)-ab*s.diff(anis,ab))/2
        zero(generator, "angular charge")
    zero((q*q+p*p)/2-ab*ad, "number symbol")
    zero(((j+1)*(j+2)+j*(j-1))/2-(j**2+j+1), "purity factor")


def mean(polynomial):
    """Integrate against 2 exp[-2(t-1)] dt on [1,infinity)."""
    p = s.Poly(s.cancel(polynomial).subs(t, t+1), t)
    return sum(c*s.factorial(k)/2**k for (k,), c in p.terms())


def lap(f, m):
    # Conjugated by exp[-(t-1)]. Keep the angular harmonic m.
    return s.factor((t*t-1)*(s.diff(f, t, 2)-2*s.diff(f, t)+f)
                    +2*t*(s.diff(f, t)-f)-m*m*f/(t*t-1))


def matter(state):
    # Entry k has occupation 2k and angular harmonic -sign(nu) k.
    out = [s.S.Zero]*(len(state)+1)
    for k, f in enumerate(state):
        n = 2*k
        out[k] += t*(n+half)*f
        out[k+1] -= w*s.sqrt((n+1)*(n+2))*f/2
        if k:
            out[k-1] -= w*s.sqrt(n*(n-1))*f/2
    return out


def shape(state):
    return [lap(f, k) for k, f in enumerate(state)]


def norm2(state):
    return mean(sum(f*f for f in state))


def norms():
    vacuum = [s.S.One]
    G = matter(vacuum)
    G[0] -= kappa*shape(vacuum)[0]
    return tuple(map(norm2, (shape(vacuum), shape(G), matter(G), [G[1]])))


def residual():
    zero(mean(1)-1, "packet norm")
    zero(mean(t*t-1)-s.Rational(3, 2), "shape spread")
    values = norms()
    target = (s.Rational(7, 2), s.Rational(44, 5),
              s.Rational(78337, 1600), s.Rational(3, 4))
    for value, expect in zip(values, target, strict=True):
        zero(value-expect, "radial norm")
    for value, upper in zip(values[:3], (2, 3, 7), strict=True):
        require(value < upper**2, "residual term upper bound")
    zero((kappa*2+kappa*3+7)/2-s.Rational(15, 4), "integrated residual")


def probability(x=s.Rational(1, 10), lower=s.Rational(1, 500), upper=s.Rational(1, 64)):
    amplitude = s.sqrt(3)*x/2
    error = s.Rational(15, 4)*x*x
    require(amplitude > error, "triangle bound no longer positive")
    require(0 < lower < (amplitude-error)**2, "pair lower claim")
    require((amplitude+error)**2 < upper < 1, "pair upper claim")
    return lower, upper


def controls():
    return [
        rejects(lambda: probability(x=s.Rational(1, 2)), ArithmeticError, "unresolved long step"),
        rejects(lambda: probability(lower=s.Rational(1, 200)), ArithmeticError, "overstated lower bound"),
        rejects(lambda: probability(upper=s.Rational(1, 100)), ArithmeticError, "overstated precision"),
    ]


def samples():
    return {"nu_magnitude": 1, "h_over_pi": "1/5", "area_increment": "1/10",
            "radial_norms_squared": list(map(str, norms())),
            "strict_pair_probability_bounds": list(map(str, probability())),
            "condition": "Specified marked Hamiltonian and regular unitary area evolution"}


if __name__ == "__main__":
    replay("H262", ("H262.md", "winding.tex", "verify_shape.py"),
           (lift_variation, oscillator, residual, probability), controls, samples)
