# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) [![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/qsc985/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard) [![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/qsc985/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

An entry for the make.fun bounty "JSON Cleanup Sprint: One Program, Perfect
Output". `main.py` (pure Python standard library) writes `/output/entry.txt`
containing the source code of a Node.js 22 program that solves the cleanup
task.

## The Node.js program

The program in `entry.txt`:

1. Reads all of stdin synchronously (`fs.readFileSync(0, "utf8")`) and parses
   it as a JSON array of records.
2. Makes one pass with a `Map`, indexing the **first** record seen for each
   `id`; later duplicates — even ones carrying different data — are dropped.
3. Sorts the survivors by ascending numeric `id`. The comparator compares ids
   directly (`(a.id > b.id) - (a.id < b.id)`) instead of subtracting, so the
   order stays exact for negative and large safe-integer ids alike.
4. Writes exactly the resulting JSON array to stdout — standard library only,
   no extra logging. An empty input array yields `[]`, and every field of
   each surviving record is preserved untouched.

## How to run

Generate the entry text:

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

Run the Node.js program it produces:

```sh
echo '[{"id":2,"v":"b"},{"id":1,"v":"a"},{"id":2,"v":"dup"}]' | node entry.txt
# [{"id":1,"v":"a"},{"id":2,"v":"b"}]
```

## Edge cases covered

- Duplicate ids with different data: the first record wins, later ones drop.
- Negative ids sort numerically (`-10` before `-2`), never as strings.
- Large safe-integer ids (up to `9007199254740991`) order exactly.
- Empty array in, `[]` out.
- Nested fields and extra properties pass through unchanged.

## License

MIT — see [LICENSE](LICENSE).
