# 8-Puzzle Solver (BFS and DFS)

## Overview

This project implements a solver for the classic **8-Puzzle** problem using two uninformed search algorithms:

- **Breadth-First Search (BFS)**
- **Depth-First Search (DFS)**

The implementation follows the concepts of **Artificial Intelligence search problems**, representing states as tuples and generating successor states through valid tile movements.

---

## Project Structure

```
.
├── puzzle8.py        # Main program and EightPuzzle problem definition
├── bfs.py            # Breadth-First Search implementation
├── dfs.py            # Depth-First Search implementation
├── auxiliares.py     # Node (No) class
└── README.md
```

---

## Problem Description

The 8-Puzzle consists of a 3×3 board containing eight numbered tiles and one empty space (represented by `0`).

Example:

```
1 2 3
4 0 6
7 5 8
```

The objective is to transform the initial configuration into the goal state:

```
1 2 3
4 5 6
7 8 0
```

Only one move is allowed at a time by sliding a tile into the empty space.

---

## Implemented Algorithms

### Breadth-First Search (BFS)

- Explores nodes level by level.
- Uses a FIFO queue.
- Always finds the shortest solution when every action has the same cost.
- Usually expands more nodes than DFS.

### Depth-First Search (DFS)

- Explores one branch as deeply as possible before backtracking.
- Uses a LIFO stack.
- Does **not** guarantee the shortest solution.
- Generally requires less memory than BFS.

---

## Node Representation

Each search node stores:

- Current state
- Parent node
- Action used to reach the state
- Path cost

The parent reference is used to reconstruct the solution path after reaching the goal.

---

## State Representation

States are represented as Python tuples.

Example:

```python
(1, 2, 3,
 4, 0, 6,
 7, 5, 8)
```

The value `0` represents the empty space.

---

## Actions

Possible actions are:

- `UP`
- `DOWN`
- `LEFT`
- `RIGHT`

Only valid moves are generated according to the current position of the empty tile.

---

## Requirements

- Python 3.8 or newer

No external libraries are required.

---

## Running the Program

### Breadth-First Search

```bash
python puzzle8.py BFS 1 2 3 4 0 6 7 5 8
```

### Depth-First Search

```bash
python puzzle8.py DFS 1 2 3 4 0 6 7 5 8
```

---

## Example Output

```
=== BFS ===

Initial State

(1, 2, 3)
(4, 0, 6)
(7, 5, 8)

Step 1 (DOWN)

(1, 2, 3)
(4, 5, 6)
(7, 0, 8)

Step 2 (RIGHT)

(1, 2, 3)
(4, 5, 6)
(7, 8, 0)

Goal State

Depth: 2
Expanded Nodes: 5
```

---

## Features

- Object-oriented implementation
- Generic search node class
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Solution path reconstruction
- Number of expanded nodes reported
- Board visualization after each move

---

## Future Improvements

Possible extensions include:

- Uniform Cost Search (UCS)
- Greedy Best-First Search
- A* Search
- Manhattan Distance heuristic
- Misplaced Tiles heuristic
- Solvability verification before searching
- Performance comparison between algorithms

---

## Author

Developed as an educational project for studying **Artificial Intelligence search algorithms** and the **8-Puzzle** problem.
