"""Local synthetic sender exercise. Supply a fresh output directory."""
import csv
import multiprocessing as mp
import platform
import socket
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

CASES = [
    ('cardigan', False, True, False, ('sent', 1, 1)),
    ('withdraw', True, True, False, ('refused', 0, 0)),
    ('lid', True, False, True, ('sent', 1, 0)),
    ('unsafe', True, False, False, ('sent', 1, 1)),
]

def receiver(sock, lid, report):
    db = sqlite3.connect(':memory:')
    db.execute('create table cup(tea text)')
    arrivals = 0
    for data in sock.makefile('rb'):
        if data != b'tea\n':
            raise ValueError(data)
        arrivals += 1
        if not lid:
            db.execute("insert into cup values ('tea')")
            db.commit()
    report.send((arrivals, db.execute('select count(*) from cup').fetchone()[0]))
    db.close()

def sender(command, approval, check, wire):
    if command != 'pour':
        raise ValueError(command)
    if check and not approval['active']:
        return 'refused'
    wire.sendall(b'tea\n')
    return 'sent'

def trial(withdraw, check, lid):
    approval = dict(active=True, colour='red')
    r, w = socket.socketpair()
    recv, report = mp.Pipe(False)
    p = mp.Process(target=receiver, args=(r, lid, report))
    p.start()
    r.close()
    report.close()
    try:
        if withdraw:
            approval['active'] = False
        else:
            approval['colour'] = 'blue'
        result = sender('pour', approval, check, w)
        w.shutdown(socket.SHUT_WR)
        if not recv.poll(3):
            raise TimeoutError('receiver')
        obs = (result, *recv.recv())
        p.join(3)
        if p.exitcode != 0:
            raise RuntimeError(p.exitcode)
        return obs
    finally:
        w.close()
        recv.close()
        if p.is_alive():
            p.terminate()
            p.join()
        p.close()

def now():
    return datetime.now(timezone.utc).isoformat()

def run(out):
    out.mkdir()
    start = now()
    passed = 0
    with (out/'results.csv').open('w', newline='') as f:
        rows = csv.writer(f)
        rows.writerow('id case withdrawn check_enabled lid expected_sender expected_received expected_committed sender received committed match'.split())
        for name, withdraw, check, lid, expected in CASES:
            for i in range(1, 101):
                obs = trial(withdraw, check, lid)
                rows.writerow([f'{name}-{i:03}', name, withdraw, check, lid, *expected, *obs, obs == expected])
                passed += obs == expected
    info = [start, now(), platform.platform(), sys.version, sqlite3.sqlite_version,
            mp.get_start_method(), f'{passed}/400 matched']
    (out/'run.txt').write_text('\n'.join(info)+'\n')
    print(*info, sep='\n')
    if passed != 400:
        raise SystemExit(1)

if __name__ == '__main__':
    run(Path(sys.argv[1]))
