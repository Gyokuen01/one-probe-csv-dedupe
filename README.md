# One-Probe CSV Dedupe in Node

[![make.fun LIVE](https://img.shields.io/badge/make.fun-LIVE-brightgreen)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty **Fastest CSV Dedupe Sprint in Node**:
a short Node program `main.mjs` that reads `/input/<id>.in` and writes
the deduplicated CSV to `/output/<id>.out`.

How it stays fast and correct:

- One synchronous read, one pass, one write; Node standard library only.
- `latin1` decoding maps bytes 1:1, so whole lines compare byte-exact
  with no UTF-8 decode cost and any encoding round-trips unchanged.
- An `indexOf("\n")` scan walks the lines: no `split()` array, no CSV
  field parsing, no trimming.
- The header is the first row; seeding it into the `Set` prints it once
  and drops any later repeat. Exact duplicate data rows are removed,
  keeping the first occurrence in original order.
- One hash probe per row: `Set.add` only grows the set for a new row,
  so no separate `has` lookup is needed.
- A trailing newline ends the scan, ignoring the single trailing empty
  line; a final row without a newline still counts. Every output line
  ends in a newline.

`main.py` is the harness entrypoint: it writes the `main.mjs` program
text to `/output/entry.txt` for judging.
