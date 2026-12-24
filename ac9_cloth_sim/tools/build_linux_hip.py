# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the Linux HIP Blender extension for an external Newton runtime."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--blender', default='blender', help='Path to the Blender executable')
    source = Path(__file__).resolve().parents[1]
    parser.add_argument('--output-dir', type=Path, default=source.parent / 'dist')
    args = parser.parse_args()
    manifest = tomllib.loads((source / 'blender_manifest.toml').read_text())
    manifest.pop('wheels')
    manifest.pop('build')
    manifest.update(platforms=['linux-x64'], name='AC9 Cloth Sim (Linux HIP)')
    args.output_dir.mkdir(parents=True, exist_ok=True)
    archive = args.output_dir.resolve() / f"{manifest['id']}-{manifest['version']}-linux-hip.zip"
    with tempfile.TemporaryDirectory(dir=archive.parent) as temp:
        stage = Path(temp) / source.name
        shutil.copytree(source, stage, ignore=shutil.ignore_patterns(
            '__pycache__', 'wheels', '.*', '*.blend[1-9]', '*.zip', 'runtime_contract.json'))
        # Only the staged package uses external dependencies. The Windows
        # split-release builder depends on the canonical introduction.
        notices = stage / 'THIRD_PARTY_NOTICES.txt'
        header, components = notices.read_text(encoding='utf-8').split('\n\n', 1)
        if 'It bundles these Python packages' not in header:
            raise ValueError('Review the updated third-party notices before packaging Linux HIP')
        notices.write_text(
            "AC9 Cloth Sim is GPL-3.0-or-later (LICENSE). The Linux HIP extension uses an external\n"
            "environment with Newton 1.6.0 and AMD's ROCm port of Warp. The build retains their licenses.\n"
            "The following wheel notices apply to the Windows distribution only.\n\n" + components,
            encoding='utf-8')
        # The upstream manifest's top-level Blender metadata consists of strings and string arrays.
        (stage / 'blender_manifest.toml').write_text(
            ''.join(f'{key} = {json.dumps(value, ensure_ascii=False)}\n' for key, value in manifest.items()),
            encoding='utf-8')
        env = dict(os.environ, BLENDER_USER_RESOURCES=str(Path(temp) / 'profile'))
        cli = [args.blender, '-b', '--factory-startup', '-noaudio', '--offline-mode', '--command', 'extension']
        package = Path(temp) / archive.name
        subprocess.run([*cli, 'build', '--source-dir', str(stage), '--output-filepath', str(package)],
                       check=True, env=env)
        subprocess.run([*cli, 'validate', str(package)], check=True, env=env)
        package.replace(archive)
    print(archive)


if __name__ == '__main__':
    main()
