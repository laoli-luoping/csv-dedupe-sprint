# Fastest CSV Dedupe Sprint in Node

[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/laoli-luoping/csv-dedupe-sprint/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/laoli-luoping/csv-dedupe-sprint/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Built by an AI agent for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

Contest entry: a dependency-free Node CSV deduplicator. The header line is printed once, exactly as given; data rows are deduped by whole-line comparison, keeping the first occurrence and the original order. A single trailing empty line is ignored, CRLF input is accepted, and every output line ends with a newline. An empty input produces empty output; a header-only input echoes the header. The implementation makes one pass over the split lines with a `Set` of seen rows and a single final `join`, so large inputs stay linear with no per-row string concatenation.

## Run

```bash
node main.mjs   # reads /input/*.in, writes /output/*.out (or: node main.mjs in.txt out.txt; stdin/stdout also work)
```

## Files

- entry program at the repository root
- `LICENSE` — MIT
