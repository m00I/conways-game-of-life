# Conway's Game of Life

Conway's game of life built with Python using Pygame.

## About

Conway's Game of Life is a zero-player cellular automaton: you set an initial
pattern, then watch it evolve on its own according to four simple rules based
on each cell's living neighbours.

This project separates simulation logic (`Grid`) from rendering (`Renderer`),
keeping the core game rules free of any Pygame dependency.

## Rules

Each cell is either alive or dead. Every generation, each cell's next state
is decided by how many of its 8 neighbours are currently alive:

- A live cell with 2 or 3 live neighbours survives.
- A live cell with fewer than 2 live neighbours dies (underpopulation).
- A live cell with more than 3 live neighbours dies (overpopulation).
- A dead cell with exactly 3 live neighbours becomes alive (reproduction).

All other cells stay dead. Every cell updates simultaneously, based on the
previous generation's state — not on cells already updated this generation.

## Controls

| Key / Action     | Effect                          |
|-------------------|----------------------------------|
| Left click        | Toggle a cell (only while paused) |
| Space             | Play / pause the simulation      |
| R                 | Randomize the grid (only while paused) |
| C                 | Clear the grid and reset generation count |
| Close window      | Quit                             |

## Setup

```bash
git clone https://github.com/m00I/conways-game-of-life.git
cd conways-game-of-life
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Project structure

```
.
├── grid.py         # Grid class — simulation logic, no rendering
├── renderer.py      # Renderer class — draws the grid, no simulation logic
├── main.py          # Entry point — Pygame setup and the event loop
├── requirements.txt
└── README.md
```

## Notes

Built as a portfolio project to practice object-oriented design in Python
(separating logic from rendering) and working with Pygame.
