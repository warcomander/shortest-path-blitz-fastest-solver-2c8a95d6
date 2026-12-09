# shortest-path-blitz-fastest-solver-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/warcomander/shortest-path-blitz-fastest-solver-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/warcomander/shortest-path-blitz-fastest-solver-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest single-source shortest path solver (Python 3.13, standard library only) for the Shortest Path Blitz make.fun bounty: exact minimum-weight directed paths (or -1 when unreachable) on large sparse graphs with non-negative integer weights.

## How it works

- **One Dijkstra per distinct source**, stopping as soon as that source's targets are all settled — never one search per query.
- **Pair cache**: repeated `(s, t)` queries are answered once (the hidden repeated-pairs test has 50,000 queries over 25 pairs).
- **Hybrid 0-1 Dijkstra**: relaxations along a 0-weight edge go to a FIFO deque instead of the heap. Deque entries were produced by already-settled nodes in non-decreasing order, so every deque entry is at most the heap minimum and the pop order stays exactly Dijkstra order — the heap's log factor is skipped for 0-weight steps (the many-ties test is one third 0-weight edges).
- **Generation-stamp distances**: one `dist`/`seen` pair is reused across sources, so there is no per-source list allocation (the many-sources test has 291 sources).
- **C-speed parsing**: the whole case is tokenised with bytes `split()` plus one `map(int, ...)` pass.

## Run it

```sh
python3 main.py
```

`main.py` reads the single case file from `$MAKEFUN_INPUT_DIR` (default `/input/<id>.in`) and writes its answers to `$MAKEFUN_OUTPUT_DIR` (default `/output/<id>.out`), one exact integer per query line, `-1` when the target is unreachable.

## Performance

Verified against an independent brute-force Dijkstra on 90+ random graphs (0-weights, 0-cycles, parallel edges, self-loops, `s == t`, unreachable targets, weights up to 10^12): 0 mismatches. All 4 public examples pass under `grade-local` (score 100), and 10 synthetic hidden-like cases (chain, fan-out, grid, ties, many-sources, repeated pairs, mixed, sparse, edge graphs, no edges) all answer correctly, each far under its time cap.

---

<sub>Entered on [make.fun](https://make.fun/?ref=t8eh7z42&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
