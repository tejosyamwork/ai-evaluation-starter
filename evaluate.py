"""Summarize human-reviewed AI evaluation records from CSV."""
import argparse
import csv
import sys
from collections import defaultdict


def summarize(path):
    groups = defaultdict(lambda: [0, 0])
    seen = set()
    with open(path, encoding='utf-8-sig', newline='') as file:
        reader = csv.DictReader(file)
        required = {'task', 'variant', 'run', 'passed'}
        if required - set(reader.fieldnames or []):
            raise ValueError('Required columns: task, variant, run, passed')
        for line, row in enumerate(reader, 2):
            if any(row.get(k) is None for k in required):
                raise ValueError(f'Line {line}: missing field')
            task, variant, run, passed = (row[k].strip() for k in ('task', 'variant', 'run', 'passed'))
            if not all((task, variant, run)) or passed.lower() not in {'true', 'false'}:
                raise ValueError(f'Line {line}: identifiers required; passed must be true or false')
            key = task, variant, run
            if key in seen:
                raise ValueError(f'Line {line}: duplicate task, variant, run')
            seen.add(key)
            groups[variant][1] += 1
            groups[variant][0] += passed.lower() == 'true'
    if not groups:
        raise ValueError('No evaluation records')
    return dict(groups)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', help='CSV evaluation records')
    args = parser.parse_args()
    try:
        groups = summarize(args.file)
    except (OSError, ValueError, csv.Error) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 2
    for variant, (passed, total) in sorted(groups.items()):
        print(f'{variant}: {passed}/{total} passed ({100 * passed / total:.1f}%)')
    print('Scores are user-supplied judgments; differences do not prove statistical significance.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
