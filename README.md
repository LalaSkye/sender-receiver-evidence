# Who stopped the pour?

If the cup is empty, how do we know whether the sender stopped?

Tim Zlomke asked what the sender would do when asked to pour. This small Python experiment follows a request for tea from the sender to a separate receiver. The receiver counts incoming messages and records each accepted pour in a temporary SQLite table.

**Two cases left the cup empty.** When the sender checked the withdrawn request, it refused to send. When we disabled that check and put a lid on the cup, every message reached the receiver. The lid gets the credit in that case.

## Results from 17 December 2026

Each row summarises 100 trials. Every trial started with approval and a fresh receiver. We changed either the cardigan colour or the approval before asking the sender to pour once.

| Case | Sender check | Messages sent | Messages received | Rows committed |
|---|---|---:|---:|---:|
| Cardigan changed, approval still active | On | 100 | 100 | 100 |
| Request withdrawn | On | 0 | 0 | 0 |
| Request withdrawn, lid on | Off | 100 | 100 | 0 |
| Request withdrawn, lid off | Off | 100 | 100 | 100 |

The lid is a switch that makes the receiver skip the database write. In the final case, we deliberately removed both safeguards to see whether the experiment could detect an unwanted effect. It did, 100 times.

All 400 observations matched the expected outcomes, including the deliberately unsafe case. The [trial records](retained/results.csv) show the expected and observed values side by side. The [run log](retained/run.txt) gives UTC times, software versions and the total. These records cover the retained rerun only. We kept no files from the first run.

## Reproduce the results

Download and extract the repository or clone it. Open a terminal in the repository root. We used Linux and Python 3.12 with the standard library. Choose a new output directory for each run.

```sh
sha256sum -c SHA256SUMS
python3 -B sender.py repeat
cmp retained/results.csv repeat/results.csv
```

Expect four checksum confirmations and `400/400 matched`. A successful `cmp` prints nothing. Each run records its own timestamps separately. Treat any timeout or process error as an incomplete run.

## What remains open

The [script](sender.py) uses one fixed sequence and defines both the behaviour and the expected outcomes. A separate process counts messages. Independent replication remains open. The checksums let readers check file consistency.

This is a synthetic demonstration. It does not test a production sender, a real payment or Olusanya Timothy’s separate case. The database exists only for the duration of each trial.

**What happens if approval is withdrawn after the sender checks it but before it sends?** This experiment leaves that question open, along with retries, an unavailable approval source and recovery after a restart.
