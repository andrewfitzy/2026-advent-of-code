![Build status](https://github.com/andrewfitzy/2026-advent-of-code/actions/workflows/build-and-test-project.yml/badge.svg)

# 2026-advent-of-code
Repository for the Advent of Code 2026 challenges

Each day, [advent of code](https://adventofcode.com/2026) presents a challenge for those of brave heart to complete.
This repo contains my answers to the 2026 version of advent of code, not all challenges have been completed. I complete
AoC to get familiar with a technology, its build tools and testing tools, it's kind of a mini-production type workflow
I follow.

This year I have chosen to use the following tools:
- Python 3.15.3
- Prek 0.5.11 - fast pre-commit hooks
- ruff 0.17.6 - fast formatting and code validation
- pytest 8.4.2
- Just 1.58.0 - alternative to make

All development is completed using [VS Code](https://code.visualstudio.com).

## Setup
Firstly create a venv.
```bash
╰─❯ uv venv -p 3.15.3 .venv --prompt aoc-2026
```

Then install the dependencies.
```bash
╰─❯ just sync
```

Then install the prek hooks.
```bash
╰─❯ prek install
```

The environment is now setup and ready to go.

## Testing
To run all the tests:
```bash
╰─❯ just test
```

To run a single test file:
```bash
╰─❯
```

## Committing
The prek hook should kick-in, when it does it will lint and prettify the code.
```bash
╰─❯ git add --all
╰─❯ git commit -a
```

## Progress
|                                                | Challenge              |                                         Task 1                                          |                                         Task 2                                          |
| :--------------------------------------------- | :--------------------- | :-------------------------------------------------------------------------------------: | :-------------------------------------------------------------------------------------: |
| [Day 01](https://adventofcode.com/2026/day/1)  | Dusty Shed             | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_01/d01_01.py) | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_01/d01_02.py) |
| [Day 02](https://adventofcode.com/2026/day/2)  | Fulminating Farmland   | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_02/d02_01.py) | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_02/d02_02.py) |
| [Day 03](https://adventofcode.com/2026/day/3)  | Foggy Forest           | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_03/d03_01.py) | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_03/d03_02.py) | |
| [Day 04](https://adventofcode.com/2026/day/4)  | Perilous Pier          |  |  |
| [Day 05](https://adventofcode.com/2026/day/5)  | Rhythmic Factory       |  |  |
| [Day 06](https://adventofcode.com/2026/day/6)  | Obscured Airfield      | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_06/d06_01.py) |  |
| [Day 07](https://adventofcode.com/2026/day/7)  | Lava Flows             | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_07/d07_01.py) |  |
| [Day 08](https://adventofcode.com/2026/day/8)  | Word Pass              | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_08/d08_01.py) |  |
| [Day 09](https://adventofcode.com/2026/day/9)  | Peaceful Parlor        |  |  |
| [Day 10](https://adventofcode.com/2026/day/10) | Icy Expanse            | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_10/d10_01.py) |  |
| [Day 11](https://adventofcode.com/2026/day/11) | Sprawling Warehouse    | [🌟](https://github.com/andrewfitzy/2026-advent-of-code/blob/main/src/day_11/d11_01.py) |  |
| [Day 12](https://adventofcode.com/2026/day/12) | Unfathomable Workshop  |  |  |
