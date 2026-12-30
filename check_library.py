import argparse
import os
import sys
from pathlib import Path

SUPPORT = {'art', 'artwork', 'bios', 'config', 'downloaded_images',
           'downloaded_videos', 'images', 'manuals', 'media', 'metadata',
           'saves', 'screenshots', 'videos'}


def scan(root):
    report, warnings = [], []
    with os.scandir(root) as entries:
        platforms = sorted(
            (e for e in entries if e.is_dir(follow_symlinks=False)
             and not Path(e.path).is_junction()),
            key=lambda e: e.name.casefold(),
        )
    for platform in platforms:
        files = size = 0
        support = []

        def walk_error(exc):
            warnings.append(f'{platform.name!r}: a directory could not be read (error {exc.errno})')

        for folder, dirs, names in os.walk(platform.path, followlinks=False, onerror=walk_error):
            base = Path(folder)
            dirs[:] = sorted(d for d in dirs if not (base / d).is_symlink()
                              and not (base / d).is_junction())
            for name in dirs:
                if name.casefold() in SUPPORT:
                    support.append((base / name).relative_to(root).as_posix())
            for name in names:
                p = base / name
                try:
                    if p.is_symlink() or not p.is_file():
                        continue
                    size += p.stat().st_size
                    files += 1
                except OSError as exc:
                    warnings.append(f'{platform.name!r}: a file could not be counted (error {exc.errno})')
        report.append((platform.name, files, size, support))
    return report, warnings


def main():
    parser = argparse.ArgumentParser(description='Inventory a game library by platform.')
    parser.add_argument('folder', type=Path, help='folder containing platform folders')
    args = parser.parse_args()
    try:
        report, warnings = scan(args.folder)
    except OSError as exc:
        print(f'Could not open the supplied folder (error {exc.errno}).', file=sys.stderr)
        return 2
    if not report:
        print('No platform folders found.')
    for name, files, size, support in report:
        print(f'{name!r}: {files:,} files | {size:,} bytes')
        for path in support:
            print(f'  possible support folder: {path!r}')
    if report:
        label = 'Partial total' if warnings else 'Total'
        count = sum(row[1] for row in report)
        total_bytes = sum(row[2] for row in report)
        print(f'{label}: {count:,} files | {total_bytes:,} bytes')
    for warning in warnings:
        print(warning, file=sys.stderr)
    return 1 if warnings else 0


if __name__ == '__main__':
    raise SystemExit(main())
