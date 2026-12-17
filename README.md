# One-Probe CSV Dedupe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Gyokuen01/one-probe-csv-dedupe/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/Gyokuen01/one-probe-csv-dedupe/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A speed-first CSV deduplication entry for the
[make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

The whole strategy fits in one line: **one read, one pass, one write.**
The input is loaded once, scanned exactly once while a hash set remembers
every row already seen, and the surviving rows are emitted in a single
write at the end. No re-reading the file, no sorting the dataset, no
second sweep to clean up after the first.

## Why one probe wins

- **One read** — the file enters memory in a single gulp, so the runtime
  never pays for repeated I/O or chunk bookkeeping.
- **One pass** — each row is hashed and checked against the seen-set
  exactly once; duplicates fall out immediately and first occurrences
  keep their original order.
- **One write** — kept rows accumulate in memory and flush together,
  avoiding per-line write calls that dominate naive implementations.

Hash-set membership is effectively constant time, so total work grows
linearly with input size and the constant factor stays tiny: a hash, a
lookup, and either a keep or a drop. That is the entire algorithm, and
that minimalism is the point — every extra pass, copy, or comparison a
dedupe tool makes is time handed straight to the leaderboard.

## Running it

The entry program is `main.py` in this repository. It follows the
competition harness contract: read the input the harness provides,
deduplicate the rows, and write the result where the harness expects it.
No third-party dependencies are required.

## Repository

- Entry: `main.py`
- License: MIT (see `LICENSE`)
- Competition: https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96
