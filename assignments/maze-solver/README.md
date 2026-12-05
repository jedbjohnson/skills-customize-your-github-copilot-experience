# 📘 Assignment: Maze Solver with Breadth-First Search

## 🎯 Objective

Build a Python program that uses breadth-first search (BFS) to find the shortest path through a maze. You will practice queue-based graph traversal, coordinate tracking, and path reconstruction.

## 📝 Tasks

### 🛠️ Explore the Maze

#### Description
Write code that treats the maze as a grid and identifies each open position connected to the start position.

#### Requirements
Completed program should:

- Represent maze locations as `(row, column)` coordinates
- Check neighboring positions in up, down, left, and right directions
- Ignore walls and positions outside the maze
- Track every open position that is reachable from the start


### 🛠️ Find the Shortest Path

#### Description
Use a queue to apply breadth-first search and find a shortest route from `S` to `E`.

#### Requirements
Completed program should:

- Implement BFS using Python's `collections.deque`
- Keep track of the previous position for each visited location
- Stop searching when the end position is reached
- Return `None` when no route from `S` to `E` exists


### 🛠️ Display the Solution

#### Description
Reconstruct and display the route found by BFS so another person can verify the result.

#### Requirements
Completed program should:

- Rebuild the complete path by following the saved previous positions
- Mark path cells with `*`, without replacing `S` or `E`
- Print the solved maze and the number of steps in the path
- Handle a maze with no valid solution by printing a clear message


### 🛠️ Test Different Mazes

#### Description
Test the solver with additional mazes to make sure it handles different layouts.

#### Requirements
Completed program should:

- Solve at least two mazes with different paths
- Include at least one maze where the end cannot be reached
- Reuse the same solving function for every maze
- Include a comment explaining why BFS guarantees a shortest path in an unweighted maze
