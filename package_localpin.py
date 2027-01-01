"""Repackage the pinned Locus 1.0.3 release for local personal signing."""

import argparse
import copy
import hashlib
import io
from pathlib import Path
import plistlib
import zipfile

UPSTREAM_SIZE = 7_152_965
UPSTREAM_SHA256 = '2af370f6222b00509a89cb8d6db409753b805644d0e5bede8cade9ef6e673b8c'
APP_ROOT = 'Payload/Locus.app/'
INFO_PLIST = APP_ROOT + 'Info.plist'


def package(source: Path, target: Path) -> str:
    with source.open('rb') as file:
        data = file.read(UPSTREAM_SIZE + 1)
    if len(data) != UPSTREAM_SIZE or hashlib.sha256(data).hexdigest() != UPSTREAM_SHA256:
        raise ValueError('Input does not match the published Locus 1.0.3 release SHA-256.')

    payload = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(data)) as upstream, zipfile.ZipFile(payload, 'w') as staged:
        for member in upstream.infolist():
            name = member.filename
            if name == APP_ROOT + 'embedded.mobileprovision' or name.startswith(APP_ROOT + '_CodeSignature/'):
                continue
            contents = upstream.read(member)
            if name == INFO_PLIST:
                config = plistlib.loads(contents)
                config.update(CFBundleDisplayName='LocalPin', CFBundleName='LocalPin',
                              CFBundleIdentifier='local.connor.localpin')
                contents = plistlib.dumps(config, fmt=plistlib.FMT_BINARY)
            staged.writestr(copy.copy(member), contents)

    contents = payload.getbuffer()
    with target.open('xb') as file:
        file.write(contents)
    return hashlib.sha256(contents).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, help='Original Locus-1.0.3.ipa from GitHub')
    parser.add_argument('target', type=Path, help='New .ipa path; existing files are not overwritten')
    args = parser.parse_args()
    try:
        digest = package(args.source, args.target)
    except (OSError, ValueError, zipfile.BadZipFile) as err:
        parser.exit(1, f'{err}\n')
    print(f'{digest}  {args.target.name}')


if __name__ == '__main__':
    main()
