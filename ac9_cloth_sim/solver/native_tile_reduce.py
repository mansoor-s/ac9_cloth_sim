# SPDX-License-Identifier: Apache-2.0
"""Warp native function bodies for AC9's packed per-particle reductions."""
import sys


def sum_lanes(width):
    # Keep the original Warp native code (including its cache key) on Windows.
    mask = {2: '0x3', 4: '0xf', 8: '0xff', 16: '0xFFFF'}[width]
    cuda = f"""#if defined(__CUDA_ARCH__)
    unsigned int mask = {mask}u << (threadIdx.x & {32 - width});
    return wp::warp_reduce(value, [](auto x, auto y) {{ return wp::add(x, y); }}, mask);
#else
    return value;
#endif
"""
    if not sys.platform.startswith('linux'):
        return cuda

    # The force (vec3) and Hessian (mat33) use the same tree. Each tile's
    # first lane consumes its sum. Shuffle every lane before testing tile bounds.
    return f"""
#if defined(__HIP_DEVICE_COMPILE__)
    const auto active = __activemask();
    auto sum = value;
    for (int offset = {width} / 2; offset > 0; offset /= 2) {{
        auto other = wp::warp_shuffle_down(sum, offset, active);
        if ((threadIdx.x % {width}) + offset < {width})
            sum = wp::add(sum, other);
    }}
    return sum;
#else
{cuda}#endif
"""
