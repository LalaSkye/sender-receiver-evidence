# Who stopped the pour?

If the cup is empty, how do we know whether the sender stopped?

Tim Zlomke asked what the sender would do when asked to pour. This small Python experiment follows a request for tea from the sender to a separate receiver. The receiver counts incoming messages and records each accepted pour in a temporary SQLite table.

**An empty cup alone cannot tell us whether the sender respected a withdrawal.** With the sender check enabled, the sender refused a withdrawn request. With the check disabled and the lid on, the message arrived. The receiver skipped the database write.

### Correction · 17 December 2026

Lala spotted the missing control and proposed a fifth case. We previously gave the lid credit for respecting the withdrawal. That was wrong. The receiver never checks approval. With the lid on, it skips every write, even when Auntie still wants her tea.

## Original four cases · 17 December 2026

Each row summarises 100 trials. Every trial started with approval and a fresh receiver. We changed either the cardigan colour or the approval before asking the sender to pour once.

| Case | Sender check | Messages sent | Messages received | Rows committed |
|---|---|---:|---:|---:|
| Cardigan changed, approval still active | On | 100 | 100 | 100 |
| Request withdrawn | On | 0 | 0 | 0 |
| Request withdrawn, lid on | Off | 100 | 100 | 0 |
| Request withdrawn, lid off | Off | 100 | 100 | 100 |

The lid is a switch that makes the receiver skip the database write. In the fourth case we disabled the sender check and left the lid off. All 100 withdrawn requests produced a database row.

All 400 observations matched the expected outcomes, including the deliberately unsafe case. The [trial records](retained/results.csv) show the expected and observed values side by side. The [run log](retained/run.txt) gives UTC times, software versions and the total. These records cover the retained rerun only. We kept no files from the first run.

## Fifth case · Separate run

We repeated the first case with one change. We put the lid on. Approval stayed active, the sender check stayed on and the cardigan changed colour as before.

| Case | Sender check | Messages sent | Messages received | Rows committed |
|---|---|---:|---:|---:|
| Cardigan changed, approval still active, lid on | On | 100 | 100 | 0 |

Every wanted message reached the receiver. The only difference in the outcome was the write count, which fell from 100 to zero. All 100 trials matched the predicted result.

The [fifth case](active_lid.py) calls the original trial function. Its [observations](fifth/results.csv) and [run log](fifth/run.txt) are separate from the [original 400 observations](https://github.com/LalaSkye/sender-receiver-evidence/blob/95a446760ba30fd2201bf09c9b1961f9ca4ecd0e/retained/results.csv). These are five deterministic cases repeated 100 times each.

## Reproduce the results

Download and extract the repository or clone it. Open a terminal in the repository root. We used Linux and Python 3.12 with the standard library. Choose a new output directory for each run.

```sh
sha256sum -c SHA256SUMS
python3 -B sender.py repeat
cmp retained/results.csv repeat/results.csv
python3 -B active_lid.py repeat-fifth
cmp fifth/results.csv repeat-fifth/results.csv
```

Expect seven checksum confirmations, `400/400 matched` and `100/100 matched`. A successful `cmp` prints nothing. Each run records its own timestamps separately. Treat any timeout or process error as an incomplete run.

## What remains open

The [script](sender.py) uses one fixed sequence and defines both the behaviour and the expected outcomes. A separate process counts messages. Independent replication remains open. The checksums let readers check file consistency.

This is a synthetic demonstration. It does not test a production sender, a real payment or Olusanya Timothy’s separate case. The database exists only for the duration of each trial.

**What happens if approval is withdrawn after the sender checks it but before it sends?** This experiment leaves that question open, along with retries, an unavailable approval source and recovery after a restart.
