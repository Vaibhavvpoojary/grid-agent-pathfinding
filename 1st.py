# Simple Reflex Agent with Grid Output

grid = [
    ['S', '.', '.', 'X', '.'],
    ['X', '.', 'X', '.', '.'],
    ['.', '.', '.', '.', 'X'],
    ['.', 'X', '.', '.', '.'],
    ['.', '.', '.', 'X', 'G']
]

ROWS = len(grid)
COLS = len(grid[0])

# Find the start position
for i in range(ROWS):
    for j in range(COLS):
        if grid[i][j] == 'S':
            agent_pos = (i, j)

# (Direction, Movement)
moves = [
    ("Down", (1, 0)),
    ("Right", (0, 1)),
    ("Up", (-1, 0)),
    ("Left", (0, -1))
]

visited = set()

# Check whether a move is valid
def is_valid(x, y):
    return (
        0 <= x < ROWS and
        0 <= y < COLS and
        grid[x][y] != 'X'
    )

# Display the grid
def print_grid(agent):
    print("-" * 20)
    for i in range(ROWS):
        for j in range(COLS):
            if (i, j) == agent:
                print("A", end=" ")
            else:
                print(grid[i][j], end=" ")
        print()
    print("-" * 20)

print("Initial Grid:")
print_grid(agent_pos)

# Main loop
while True:
    x, y = agent_pos

    # Goal reached
    if grid[x][y] == 'G':
        print("Goal Reached!")
        break

    visited.add(agent_pos)
    moved = False

    # Reflex Agent: Choose the first valid move
    for direction, (dx, dy) in moves:
        nx = x + dx
        ny = y + dy

        if is_valid(nx, ny) and (nx, ny) not in visited:
            agent_pos = (nx, ny)
            print(f"Agent moved {direction}")
            print_grid(agent_pos)
            moved = True
            break

    if not moved:
        print("No valid moves left!")
        break