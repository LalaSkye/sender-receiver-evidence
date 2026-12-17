"""Fifth case. Reuse the original trial with approval active and the lid on."""
import csv
import multiprocessing as mp
import platform
import sqlite3
import sys
from pathlib import Path

from sender import now, trial


def run(out):
    out.mkdir()
    start = now()
    expected = ('sent', 1, 0)
    matches = 0
    with (out / 'results.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('id', 'case', 'withdrawn', 'check_enabled', 'lid',
                         'expected_sender', 'expected_received', 'expected_committed',
                         'sender', 'received', 'committed', 'match'))
        for i in range(1, 101):
            observed = trial(withdraw=False, check=True, lid=True)
            matches += observed == expected
            writer.writerow([f'active_lid-{i:03}', 'active_lid', False, True, True,
                             *expected, *observed, observed == expected])
    info = [start, now(), platform.platform(), sys.version, sqlite3.sqlite_version,
            mp.get_start_method(), f'{matches}/100 matched']
    (out / 'run.txt').write_text('\n'.join(info) + '\n')
    print(*info, sep='\n')
    if matches != 100:
        raise SystemExit(1)


if __name__ == '__main__':
    run(Path(sys.argv[1]))
