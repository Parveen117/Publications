"""Exact controls for H243, with both signs of the longitudinal momentum."""

import sympy as sp


def radial_current():
    r, eta = sp.symbols("r eta", positive=True)
    longitudinal, momentum = sp.symbols("longitudinal momentum", real=True, nonzero=True)
    amplitude = sp.Function("a", real=True)(r)
    density = sp.sinh(r)
    section = amplitude / sp.sqrt(density)
    transformed = -sp.sqrt(density) * (section.diff(r, 2) + sp.coth(r) * section.diff(r)) / 2
    expected = -amplitude.diff(r, 2) / 2 + (1 - 1 / density**2) * amplitude / 8
    assert sp.simplify(sp.expand_trig(transformed - expected)) == 0

    wave = amplitude * sp.exp(sp.I * momentum * r / eta)
    kinetic = -eta**2 * (wave.diff(r, 2) + sp.coth(r) * wave.diff(r)) / (2 * longitudinal)
    real_jets = dict(zip([amplitude.diff(r), amplitude.diff(r, 2)],
                         sp.symbols("first_jet second_jet", real=True)))
    local_energy = sp.simplify(sp.conjugate(wave) * kinetic).xreplace(real_jets)
    probability_change = 2 * sp.im(local_energy) / eta
    current = momentum * amplitude**2 / longitudinal
    divergence = ((density * current).diff(r) / density).xreplace(real_jets)
    assert sp.simplify(probability_change + divergence) == 0


def coupled_potential():
    # n=2 in the principal-axis basis |2,0>, |1,1>, |0,2>.
    z = sp.symbols("z", positive=True)
    identity = sp.eye(3)
    transfer = sp.sqrt(2) * sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    angular = -sp.I * (transfer - transfer.T)
    difference = sp.diag(2, 0, -2)
    assert (angular**2)[0, 2] == -2
    assert angular**2 * difference != difference * angular**2

    def potential(exp_minus_t):
        # z=exp(-r); eta=k=kappa=1 for this full matrix example.
        sh = (1 - z**2) / (2 * z)
        ch = (1 + z**2) / (2 * z)
        return ((angular**2 - identity) / (8 * sh**2)
                + exp_minus_t * (3 * ch * identity + sh * difference) / 2
                + exp_minus_t**2 * sh**2 * identity / 2)

    def limit(matrix):
        return matrix.applyfunc(lambda entry: sp.limit(entry, z, 0, dir="+"))

    # r=t/2 gives exp(-t)=z^2; the residual is small and non-scalar.
    subcritical = potential(z**2)
    leading = (3 * identity + difference) / 4
    assert limit(subcritical / z) == leading
    second = (angular**2 - identity) / 2 + identity / 8
    assert limit((subcritical - z * leading) / z**2) == second
    # r=t keeps a positive nonzero interaction. The interior Cook bound
    # cannot be extended to this ray just by substituting beta=1.
    assert limit(potential(z)) == leading + identity / 8
    offset_exp = sp.symbols("offset_exp", positive=True)
    sh_at_offset = (offset_exp / z - z / offset_exp) / 2
    assert sp.limit(z**2 * sh_at_offset**2, z, 0) == offset_exp**2 / 4


def velocity_and_phase():
    p, z = sp.symbols("p z", real=True)
    eta, magnitude, t, ell = sp.symbols("eta magnitude t ell", positive=True)
    for sign in (-1, 1):
        longitudinal = sign * magnitude
        energy = longitudinal / 2 + (p**2 / 2 + eta**2 / 8) / longitudinal
        translated = t * (energy - energy.subs(p, p - eta * z / t)) / eta
        assert sp.simplify(sp.limit(translated, t, sp.oo) - z * p / longitudinal) == 0
        # a(p)=sqrt(30/|lambda|)*v*(1-v), 0<v=p/lambda<1.
        # Compute both branch integrals in the actual increasing-p orientation.
        amplitude2 = 30 / magnitude * (p / longitudinal)**2 * (1 - p / longitudinal)**2
        bounds = (p, 0, magnitude) if sign == 1 else (p, -magnitude, 0)
        moments = [sp.integrate((p / longitudinal)**m * amplitude2, bounds) for m in range(3)]
        assert moments == [1, sp.Rational(1, 2), sp.Rational(2, 7)]
        assert moments[2] - moments[1]**2 == sp.Rational(1, 28)

    # z=exp(-r), ell=|m*k|. The oscillatory integral by parts gains exp(-r).
    inverse_phase_speed = 1 / (2 * sp.pi * ell * (1 / z - z) / 2)
    inverse_slope = -z * sp.diff(inverse_phase_speed, z)
    assert sp.simplify(inverse_phase_speed - z / (sp.pi * ell * (1 - z**2))) == 0
    assert sp.simplify(inverse_slope + z * (1 + z**2) / (sp.pi * ell * (1 - z**2)**2)) == 0


def large_area_virial():
    # x=cosh(r); invariant radial volume is constant times dx.
    x, rho = sp.symbols("x rho", positive=True)
    m, n, polarization = sp.symbols("m n polarization", real=True)
    state = sp.Function("f")(x)
    metric = x**2 - 1
    vector = metric / x
    div = vector.diff(x)
    def laplacian(f):
        return (metric * f.diff(x)).diff(x)

    assert sp.simplify(div - 1 - 1 / x**2) == 0
    assert sp.simplify(laplacian(div) - (2 / x**2 - 6 / x**4)) == 0
    # Test the entire kinetic differential commutator, including angular terms.
    def kinetic(f):
        return -(laplacian(f) - m**2 * f / metric) / 2

    def dilation(f):
        return vector * f.diff(x) + div * f / 2

    commutator = kinetic(dilation(state)) - dilation(kinetic(state))
    expected = (-(metric * state.diff(x) / x**2).diff(x) + m**2 * state / metric
                - laplacian(div) * state / 4)
    assert sp.simplify(commutator - expected) == 0
    matter = rho * ((n + 1) * x + polarization * sp.sqrt(metric))
    helix = rho**2 * metric
    matter_derivative = rho * ((n + 1) * metric / x + polarization * sp.sqrt(metric))
    assert sp.simplify(vector * matter.diff(x) - matter_derivative) == 0
    assert sp.simplify(vector * helix.diff(x) - 2 * helix) == 0


if __name__ == "__main__":
    radial_current()
    coupled_potential()
    velocity_and_phase()
    large_area_virial()
    print("PASS H243: radial current, two-particle Cook window, boundary, branch speed, spin and virial.")
