# SPDX-License-Identifier: GPL-3.0-or-later
"""Build solver/quick_cloth's library from its sources with the CUDA toolkit's compiler."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parents[1] / 'solver'
sys.path.insert(0, str(HERE))
from quick_cloth import engine  # noqa: E402


def compiler():
    for path in (os.environ.get('NVCC'), shutil.which('nvcc'), '/usr/local/cuda/bin/nvcc'):
        if path and os.path.exists(path):
            return path
    raise SystemExit("The CUDA toolkit's nvcc was not found (set NVCC to its path)")


def main():
    out = Path(engine.path())
    out.parent.mkdir(exist_ok=True)
    temp = out.with_suffix('.tmp')
    # -arch=sm_75: machine code for that generation, and PTX the driver translates for newer ones. The source by its bare
    # name: the library keeps it, and a path would tell whose computer it was built on
    subprocess.run([compiler(), '-O3', '-std=c++17', '-arch=sm_75', '--use_fast_math', '-shared', '-Xcompiler', '-fPIC,-O3',
                    '-o', str(temp), 'engine.cu'], cwd=HERE / 'quick_cloth' / 'src', check=True)
    temp.replace(out)
    for old in out.parent.glob('quick_cloth-*.so'):
        if old != out:
            old.unlink()
    print(out)


if __name__ == '__main__':
    main()
