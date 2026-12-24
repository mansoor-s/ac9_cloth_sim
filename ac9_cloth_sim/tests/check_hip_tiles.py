# SPDX-License-Identifier: GPL-3.0-or-later
"""Check the production Native 3 force and Hessian reductions on the HIP GPU."""
from pathlib import Path
import runpy
import sys

import numpy as np
import warp as wp


def check_width(width, sum_vector, sum_matrix, device):
    @wp.kernel(module='unique', enable_backward=False)
    def reduce_tiles(vectors: wp.array(dtype=wp.vec3), matrices: wp.array(dtype=wp.mat33)):
        tid = wp.tid()
        n = float(tid + 1)
        v = sum_vector(wp.vec3(n, -n, 2.0 * n))
        h = sum_matrix(wp.mat33(n, -n, n, 2.0 * n, n, -n, n, n, n))
        if tid % width == 0:
            vectors[tid // width] = v
            matrices[tid // width] = h

    count = 128
    vectors = wp.empty(count // width, dtype=wp.vec3, device=device)
    matrices = wp.empty(count // width, dtype=wp.mat33, device=device)
    wp.launch(reduce_tiles, dim=count, inputs=[vectors, matrices], block_dim=32, device=device)
    sums = np.arange(1, count + 1).reshape(-1, width).sum(axis=1)
    np.testing.assert_array_equal(vectors.numpy(), sums[:, None] * [1, -1, 2])
    coefficients = np.array([[1, -1, 1], [2, 1, -1], [1, 1, 1]])
    np.testing.assert_array_equal(matrices.numpy(), sums[:, None, None] * coefficients)


if __name__ == '__main__':
    device = wp.get_device()
    if not getattr(device, 'is_hip', False):
        raise SystemExit('An AMD Warp runtime and a visible HIP device are required.')
    solver = Path(__file__).resolve().parents[1] / 'solver'
    sys.path.insert(0, str(solver))
    # Load AC9's modified Newton functions exactly as the simulation worker does.
    try:
        runpy.run_path(str(solver / 'newton_vbd.py'), init_globals={'_AC9_PREWARM': True})
    except SystemExit as exc:
        if exc.code not in (0, None):
            raise
    import native_experimental_packed as packed
    import native_experimental_small_tiles as tiles

    for width in (2, 4, 8):
        check_width(width, getattr(tiles, f'sum_{width}_vec'), getattr(tiles, f'sum_{width}_mat'), device)
    check_width(16, packed.half_sum_vec, packed.half_sum_mat, device)
    print(f'Force and Hessian subgroup sums passed on {device.name} ({device.arch_name})')
