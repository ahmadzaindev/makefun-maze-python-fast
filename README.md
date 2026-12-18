# makefun-maze-python-fast

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ahmadzaindev/makefun-maze-python-fast/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/ahmadzaindev/makefun-maze-python-fast/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

**Bidirectional Level BFS on a Wall-Padded Byte Grid** — each maze is padded with a one-cell wall border so neighbours are always ±1/±width with no bounds checks and no row wrap-around; walls and both search sides live in one bytearray visited map marked by a C-speed translate, and the smaller frontier expands one whole level at a time, so corridors stay cheap (tiny frontier) and open grids meet in the middle. All three public examples match byte-for-byte; the 6-maze practice file (276 KB) solves in about 70 ms of solver time, about 4× a plain deque BFS, and the solver is fuzz-verified against brute-force BFS on 3,003 random and structured mazes (serpentines, pillars, open grids, 1×1900 and 1200×1 corridors).

## Run it

```sh
python3 main.py
```

Reads the mazes from the single file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes one answer line per maze to `/output` (or `$MAKEFUN_OUTPUT_DIR`) with `.in` replaced by `.out`. Python 3.13, standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ahmadzaindev&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
