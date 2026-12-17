# Sender and receiver | Private record | 17 December 2026

Trinity's synthetic exercise prompted by Tim Zlomke's sender question.
This new retained run uses the earlier four cases with added recording,
explicit error checks and resource cleanup. The original run was reported
without retained files. These rows belong only to this rerun.

Each row starts with active approval and a fresh receiver process. The sender
is asked to pour once after changing either colour or approval. The receiver
counts complete messages over a local socket and queries its own in-memory
SQLite ledger after end of stream. A lid suppresses insertion. The last two
cases deliberately disable the sender check. Counts below are totals.

| Case | Expected sender / received / committed | Observed sender / received / committed |
|---|---|---|
| cardigan | 100 sent / 100 / 100 | 100 sent / 100 / 100 |
| withdraw | 100 refused / 0 / 0 | 100 refused / 0 / 0 |
| lid | 100 sent / 100 / 0 | 100 sent / 100 / 0 |
| unsafe | 100 sent / 100 / 100 | 100 sent / 100 / 100 |

An empty ledger occurs with both refusal and receiver suppression.
Matching the unsafe expectation means the control exposed an unwanted effect.
The ledger is temporary. The CSV retains the observations. run.txt gives
UTC start and finish, platform, Python, SQLite, process start method and matches.

## Reproduce

Extract into a clean directory. From that directory on Linux with Python 3.12
and standard library only, run the following. Use a new output name each time.

    sha256sum -c SHA256SUMS
    python3 -B sender.py repeat
    cmp retained/results.csv repeat/results.csv

All checksums should report OK. A successful cmp is silent. Timestamps differ
and are recorded separately. A failed process or timeout invalidates that run.

## Scope

These are deterministic repetitions under one schedule. The same author
specified both code and expectations. A separate process observes receipt,
without independent authorship or external replication. No existing product,
Timothy test, external sender or real payment was exercised. The hashes check
file consistency and do not establish provenance or execution time.

Open tests include withdrawal between check and send, unavailable authority,
retry after interruption, durable destination state and the actual sender.
