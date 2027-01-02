#!/usr/bin/env python3
"""Read the shared release version used by build scripts and CI artifact names."""
import os
from pathlib import Path
import re


def version():
    version_file = Path(__file__).resolve().parents[2] / 'resources/mm3d/release-version.txt'
    ref = os.environ.get('GITHUB_REF', '')

    if ref.startswith('refs/tags/'):
        value = ref.removeprefix('refs/tags/').lstrip('v')
    else:
        value = version_file.read_text().strip()

    if not re.fullmatch(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-(?:beta|rc)\.[1-9][0-9]*)?', value):
        raise ValueError(f'Invalid release version: {value!r}')

    if ref.startswith('refs/tags/') and version_file.read_text().strip() != value:
        version_file.write_text(f'{value}\n')

    return value


if __name__ == '__main__':
    print(version())
