from collections import deque


MAZE = [
    "#############",
    "#S....#.....#",
    "#.###.#.###.#",
    "#...#...#...#",
    "###.#####.#.#",
    "#...#.....#.#",
    "#.###.#####.#",
    "#.....#....E#",
    "#############",
]


def find_start_and_end(maze):
    """Return the (row, column) locations of S and E."""
    start = None
    end = None

    # TODO: Find the maze positions containing S and E.

    return start, end


def get_neighbors(maze, position):
    """Return open positions next to position."""
    row, column = position
    neighbors = []

    # TODO: Check the positions above, below, left, and right.
    # Add a position only when it is inside the maze and is not a wall.

    return neighbors


def solve_maze(maze):
    """Return a shortest path from S to E, or None if no path exists."""
    start, end = find_start_and_end(maze)
    queue = deque([start])
    visited = {start}
    previous = {}

    # TODO: Search the maze using breadth-first search.
    # Save the position before each newly visited position in previous.

    # TODO: If end was reached, reconstruct and return the path.
    # Return None when the queue becomes empty without reaching end.

    return None


def display_solution(maze, path):
    """Print the maze with the solution path marked by asterisks."""
    if path is None:
        print("No path to the exit was found.")
        return

    solved_maze = [list(row) for row in maze]

    # TODO: Mark the path, keeping S and E unchanged.

    for row in solved_maze:
        print("".join(row))
    print(f"Path length: {len(path) - 1} steps")


path = solve_maze(MAZE)
display_solution(MAZE, path)
