# Linux HIP setup and verification

The Linux x86-64 extension runs AC9’s Newton solver in a separate Python environment with AMD’s ROCm port of Warp. It uses the same pattern, sewing and simulation controls as the Windows add-on. It requires a visible HIP device. The Windows extension continues to use its bundled NVIDIA runtime.

## Build on Fedora

The tested configuration is Fedora 45, ROCm 7.2, a Radeon RX 6900 XT (gfx1030) and Blender 5.3.0. The build script uses Fedora’s ROCm paths. Install the HIP development tools including `rocm-hip-devel`, `rocm_agent_enumerator`, a C++ toolchain, Git, uv and Python 3.11 or newer. Check that your user has access to the GPU. Run these commands from the repository root.

```sh
bash ac9_cloth_sim/tools/hip/build_runtime.sh
python3 ac9_cloth_sim/tools/build_linux_hip.py --blender /path/to/blender
```

The first command downloads pinned sources, applies the Fedora linker and HIP graph capture fixes, builds Warp, installs Newton 1.6.0 and checks the force and Hessian reductions on the GPU. It creates a Python 3.12 environment in `.venv/hip`. If the machine reports multiple architectures, set `HIP_ARCH` to the target GPU’s architecture before running the build. Keep both `.venv/hip` and `.venv/hip-build` in place because the environment uses the compiled Warp checkout.

The second command builds and validates the extension ZIP in `dist/`. In Blender, use **Preferences → Add-ons → Install from Disk** to install the ZIP ending in `-linux-hip.zip`. Enable **AC9 Cloth Sim (Linux HIP)**. In its preferences, set **Newton Python** to the absolute path printed by the first command. Use the path ending in `.venv/hip/bin/python` so Python finds the environment’s packages. The ZIP contains no solver wheels.

## Check a simulation

Run **Simulate** on a garment. Enable **Keep Simulate Frames** before starting if you want to inspect the assembly on the timeline. Each stage’s `run_log.json` records the HIP device name and architecture. If the solver reports that no HIP device is available, check GPU access and the configured interpreter.

For a repeatable check from the source checkout, run the following commands. The first verifies lane groups of 2, 4, 8 and 16. The second sews two panels over a collision object and checks the device, seam closure, gravity and contact through the staged solver.

```sh
.venv/hip/bin/python ac9_cloth_sim/tests/check_hip_tiles.py
AC9_CLOTH_SIM_PYTHON="$PWD/.venv/hip/bin/python" /path/to/blender \
  -b --factory-startup --disable-autoexec --offline-mode -noaudio \
  --python-exit-code 1 --python ac9_cloth_sim/tests/check_gpu_garment.py
```
