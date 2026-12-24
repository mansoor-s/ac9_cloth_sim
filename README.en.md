# AC9 Cloth Sim

[日本語](README.md)

A Blender add-on for making garments while moving between 2D patterns and 3D clothes.
Draw patterns, sew them together, dress an avatar, and check the silhouette and drape with a physics simulation.
You can also start from existing patterns (BOM.xml, DXF) or a mesh with UV seams.

**[Docs (English)](https://openfashion-labs.github.io/ac9_cloth_sim/) · [ドキュメント（日本語）](https://openfashion-labs.github.io/ac9_cloth_sim/ja/)**

## Requirements and development status

Windows 64-bit / Blender 5.2 (5.2.3 or later recommended) / NVIDIA GeForce RTX 20, 30, 40 or 50 series.
See the docs for detailed requirements and the scope of GPU verification.

This is alpha software. Features and controls may change. Saved .blend files may not open in a later version.

For an experimental Linux x86-64 build on AMD GPUs, see [Linux HIP setup and verification](docs/linux-hip.md).

## Installation

**[Installation steps (docs)](https://openfashion-labs.github.io/ac9_cloth_sim/installation/)** — drag the button on the [Installation links](https://openfashion-labs.github.io/ac9_cloth_sim/installation/) into Blender. The docs cover the first-time steps, adding the physics engine, and manual ZIP installation.

## Help

See the docs for usage and troubleshooting. Report bugs through [Issues](https://github.com/openfashion-labs/ac9_cloth_sim/issues).

## License

The add-on itself is free, including commercial use, under [GPL-3.0-or-later](LICENSE). Copyright (C) 2026 OpenFashion.
Modified Newton components use [Apache-2.0](ac9_cloth_sim/solver/newton_patch/LICENSE) ([NOTICE](ac9_cloth_sim/solver/newton_patch/NOTICE)).
Third-party components retain their respective terms; see [THIRD_PARTY_NOTICES.txt](ac9_cloth_sim/THIRD_PARTY_NOTICES.txt).
The bundled avatar is [CC0 1.0](ac9_cloth_sim/avatar_LICENSE.txt).
