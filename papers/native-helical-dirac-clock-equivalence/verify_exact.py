"""Exact sign and spectral-measure controls for H237."""

import sympy as sp


def matrix_zero(matrix):
    return all(sp.simplify(sp.trigsimp(entry)) == 0 for entry in matrix)


def moving_frame():
    # The positive, noncommuting B(u) in this finite control has exact U.
    u = sp.symbols("u", real=True)
    rotation = sp.Matrix([[sp.cos(u), -sp.sin(u)], [sp.sin(u), sp.cos(u)]])
    angular = sp.Matrix([[0, -1], [1, 0]])
    levels = sp.diag(4, 5)
    phase = sp.diag(sp.exp(4 * sp.I * u), sp.exp(5 * sp.I * u))
    propagator = rotation * phase
    identity = sp.eye(2)
    longitudinal = 2
    potential = longitudinal * (rotation * levels * rotation.T - sp.I * angular - identity)
    start = potential.subs(u, 0)
    turn = potential.subs(u, sp.pi / 2)
    assert start * turn != turn * start
    assert matrix_zero(potential - potential.H)
    assert matrix_zero(propagator.H * propagator - identity)
    drift = longitudinal**2 * identity / 2 + potential
    assert matrix_zero(sp.I * longitudinal * propagator.diff(u) + drift * propagator)
    # Dress an initially diagonal unitary readout which fails to commute with B(0).
    readout = sp.diag(sp.I, -1)
    assert start * readout != readout * start
    dressed = rotation * readout * rotation.T
    assert matrix_zero(propagator * readout * propagator.H - dressed)
    assert matrix_zero(sp.I * longitudinal * dressed.diff(u) + potential * dressed - dressed * potential)


def averaging():
    eta, magnitude, t = sp.symbols("eta magnitude t", positive=True)
    z = sp.symbols("z", real=True)
    # At either fixed longitudinal momentum the Fourier transform of exp(-nu**2)
    # gives an integrable clock autocorrelation, including its Jacobian.
    for sign in (-1, 1):
        longitudinal = sign * magnitude
        gaussian = sp.sqrt(sp.pi) * sp.exp(-(longitudinal * z / (2 * eta))**2)
        weight = sp.integrate(gaussian, (z, -sp.oo, sp.oo)) / (2 * sp.pi * eta)
        assert sp.simplify(weight - 1 / magnitude) == 0
        coefficient = 1 / (sp.sqrt(2 * sp.pi * eta) * magnitude)
        flux = 2 * magnitude * (sp.sqrt(sp.pi * eta) * coefficient)**2
        assert sp.simplify(flux - weight) == 0
    # Integrating the same Gaussian over a continuum of momenta through zero
    # changes the large-time envelope to 1/t.
    correlation = sp.sqrt(sp.pi) * sp.integrate(
        sp.exp(-z**2 * (1 + t**2 / (4 * eta**2))), (z, -sp.oo, sp.oo)
    )
    assert sp.simplify(correlation - sp.pi / sp.sqrt(1 + t**2 / (4 * eta**2))) == 0
    assert sp.limit(t * correlation, t, sp.oo) == 2 * sp.pi * eta
    # Multiplication by longitudinal momentum lowers delta derivative order.
    probe = sum((j + 1) * z**j for j in range(8))
    for j in range(1, 7):
        delta = (-1)**j * sp.diff(z * probe, z, j).subs(z, 0)
        previous = (-1)**(j - 1) * sp.diff(probe, z, j - 1).subs(z, 0)
        assert delta == -j * previous


def wrapped_phase():
    rate, winding = sp.symbols("rate winding", positive=True)
    t = sp.symbols("t", real=True)
    # A normalized radial density in y=cosh(r)-1, summed over all |k|y=j+t.
    decay = rate / winding
    density = decay * sp.exp(-decay * t) / (1 - sp.exp(-decay))
    primitive = -sp.exp(-decay * t) / (1 - sp.exp(-decay))
    assert sp.simplify(primitive.diff(t) - density) == 0
    assert sp.simplify(primitive.subs(t, 1) - primitive.subs(t, 0)) == 1
    for sign in (-1, 1):
        first_moment = sp.integrate(density * sp.exp(-2 * sp.pi * sp.I * sign * t), (t, 0, 1))
        direct = rate / (rate + 2 * sp.pi * sp.I * sign * winding)
        assert sp.simplify(first_moment - direct) == 0


if __name__ == "__main__":
    moving_frame()
    averaging()
    wrapped_phase()
    print("PASS H237: moving frame, Dirac commutator, branch measure, threshold and wrapped phase.")
