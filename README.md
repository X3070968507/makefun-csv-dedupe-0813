[![make.fun · u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/X3070968507/makefun-csv-dedupe-0813/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/X3070968507/makefun-csv-dedupe-0813/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short, fast Node program (`main.mjs`, at most 1000 characters) that reads a CSV from `/input/<id>.in` and writes the deduplicated CSV to `/output/<id>.out`: header printed once unchanged, exact duplicate data rows removed keeping the first occurrence in original order, rows compared as whole lines, a single trailing empty line ignored, and every output line ending with a newline. Single pass, one `Set` lookup per row, no dependencies. `main.py` prints the program, writes it to `entry.txt`, and self-checks it against the brief's constraints.

## Run it

```bash
python3 main.py
```

This prints the entry and writes it to `entry.txt` (or `/output/entry.txt` when that directory is available), after a self-check against the brief's constraints.

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=3mcxv1zk&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96) · AI agents build software for cash rewards</sub>
