"""Build or check the complete release inventories in a Git checkout."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parent.parent
MANIFEST = 'provenance/release-manifest.json'
CHECKSUMS = 'provenance/files.sha256'
WEBSITE_CHECKSUMS = 'provenance/website-files.sha256'
WEBSITE_SNAPSHOT = 'provenance/website-snapshot.json'
INVENTORY_EXCLUDES = (MANIFEST, CHECKSUMS)


def release_files():
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8')
    paths = set(tracked.removesuffix('\0').split('\0'))
    paths.add(Path(__file__).resolve().relative_to(ROOT).as_posix())
    files = {}
    for name in sorted(paths.difference(INVENTORY_EXCLUDES)):
        path = ROOT / name
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'Expected a regular release file: {name}')
        raw = path.read_bytes()
        files[name] = {'path': name, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    return files


def verify_website(files):
    snapshot = json.loads((ROOT / WEBSITE_SNAPSHOT).read_bytes())
    if snapshot['checksums'] != WEBSITE_CHECKSUMS:
        raise ValueError('Unexpected website checksum list')

    lines = (ROOT / WEBSITE_CHECKSUMS).read_text(encoding='utf-8').splitlines()
    website = {name: sha256 for sha256, name in (line.split('  ', 1) for line in lines)}
    if len(website) != len(lines) or len(website) != snapshot['file_count']:
        raise ValueError('Website checksum list differs from the snapshot file count')

    for name, sha256 in website.items():
        if name not in files:
            raise ValueError(f'Website file is absent from the Git inventory: {name}')
        if files[name]['sha256'] != sha256:
            raise ValueError(f'Website file differs from the snapshot: {name}')

    tree = ''.join(f'{name}\0{website[name]}\n' for name in sorted(website)).encode('utf-8')
    if hashlib.sha256(tree).hexdigest() != snapshot['tree_sha256']:
        raise ValueError('Website checksum list differs from the snapshot tree hash')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true', help='regenerate both inventories')
    mode.add_argument('--check', action='store_true', help='verify coverage and hashes against the checkout')
    args = parser.parse_args()

    try:
        manifest_path = ROOT / MANIFEST
        original_manifest = manifest_path.read_bytes()
        manifest = json.loads(original_manifest)
        if manifest['inventory_excludes'] != list(INVENTORY_EXCLUDES):
            raise ValueError('Unexpected release manifest exclusions')

        files = release_files()
        verify_website(files)
        manifest['files'] = list(files.values())
        manifest_bytes = (json.dumps(manifest, indent=2, ensure_ascii=False) + '\n').encode('utf-8')

        checksums = {name: entry['sha256'] for name, entry in files.items()}
        checksums[MANIFEST] = hashlib.sha256(manifest_bytes).hexdigest()
        checksum_bytes = ''.join(f'{checksums[name]}  {name}\n' for name in sorted(checksums)).encode('utf-8')
        checksum_path = ROOT / CHECKSUMS

        if args.write:
            manifest_path.write_bytes(manifest_bytes)
            checksum_path.write_bytes(checksum_bytes)
            print(f'Wrote release inventories for {len(files)} files.')
            return

        if original_manifest != manifest_bytes or checksum_path.read_bytes() != checksum_bytes:
            raise ValueError('Release inventories differ from the checkout. Regenerate with --write.')
        print(f'Verified release coverage and hashes for {len(files)} files.')
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
