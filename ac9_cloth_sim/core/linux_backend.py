# SPDX-License-Identifier: GPL-3.0-or-later
"""Linux GPU backend (CUDA or HIP), chosen in the add-on preferences and mirrored to AC9_LINUX_BACKEND so the
session worker threads read it without bpy."""
import os
import sys

BACKENDS = ('CUDA', 'HIP')


def current():
    if not sys.platform.startswith('linux'):
        return 'CUDA'
    value = os.environ.get('AC9_LINUX_BACKEND', 'CUDA').upper()
    return value if value in BACKENDS else 'CUDA'


def set_current(value):
    os.environ['AC9_LINUX_BACKEND'] = value if value in BACKENDS else 'CUDA'
