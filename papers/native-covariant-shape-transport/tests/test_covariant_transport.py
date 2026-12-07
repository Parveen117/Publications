"""Finite shape-grid witness for covariant link transport and zero mode."""

import unittest

import numpy as np


def rotation(t):
    return np.array([[np.cos(t), -np.sin(t)],
                     [np.sin(t), np.cos(t)]])


def joint(n=11, extent=.8, alpha=.2, adapted=False):
    grid = np.linspace(0., extent, n)
    step = grid[1]-grid[0]
    out = np.zeros((2*n, 2*n))
    projections = []
    for j, t in enumerate(grid):
        h = rotation(t)[:, 0]
        p = np.outer(h, h)
        projections.append(p)
        out[2*j:2*j+2, 2*j:2*j+2] += np.eye(2)-p
    for j in range(n-1):
        link = rotation(step) if adapted else np.eye(2)
        sl = slice(2*j, 2*j+2)
        sr = slice(2*j+2, 2*j+4)
        out[sl, sl] += alpha*np.eye(2)/step**2
        out[sr, sr] += alpha*np.eye(2)/step**2
        out[sr, sl] -= alpha*link/step**2
        out[sl, sr] -= alpha*link.T/step**2
    return out, grid, projections


class CovariantTransportTest(unittest.TestCase):
    def test_fixed_connection_cost_and_parallel_zero_mode(self):
        fixed, _, _ = joint(adapted=False)
        adapted, grid, _ = joint(adapted=True)
        self.assertGreater(np.linalg.eigvalsh(fixed)[0], 0.)
        vacuum_section = np.concatenate([rotation(t)[:, 0] for t in grid])
        self.assertLess(np.linalg.norm(adapted@vacuum_section), 1e-11)
        self.assertAlmostEqual(np.linalg.eigvalsh(adapted)[0], 0., places=11)
        self.assertGreater(np.linalg.eigvalsh(adapted)[1], 0.)

    def test_parallel_frame_is_unitary_equivalent(self):
        # Reconstruct with adapted links, then rotate each fiber into
        # its parallel frame. Both the link and vacuum become constant.
        adapted, grid, _ = joint(adapted=True)
        frame = np.zeros_like(adapted)
        for j, t in enumerate(grid):
            frame[2*j:2*j+2, 2*j:2*j+2] = rotation(-t)
        transformed = frame@adapted@frame.T
        n = len(grid)
        step = grid[1]-grid[0]
        lap = np.diag([1.]+[2.]*(n-2)+[1.])
        lap += np.diag([-1.]*(n-1), 1)
        lap += np.diag([-1.]*(n-1), -1)
        expected = .2*np.kron(lap/step**2, np.eye(2))
        expected += np.kron(np.eye(n), np.diag([0., 1.]))
        self.assertTrue(np.allclose(transformed, expected, atol=1e-12))

    def test_covariant_overlap_defect(self):
        _, grid, projections = joint(adapted=True)
        trivial_average = sum(projections)/len(grid)
        transported_average = sum(
            rotation(-t)@p@rotation(t)
            for t, p in zip(grid, projections)
        )/len(grid)
        self.assertGreater(1-np.linalg.eigvalsh(trivial_average)[-1], 0.)
        self.assertAlmostEqual(
            1-np.linalg.eigvalsh(transported_average)[-1], 0., places=12
        )


if __name__ == "__main__":
    unittest.main()
