from queue import PriorityQueue

# Goal State
goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# Heuristic: Count misplaced tiles
def heuristic(state):
    count = 0
    for i in range(3):
        for j in range(3):
            if state[i][j] != 0 and state[i][j] != goal[i][j]:
                count += 1
    return count

# Find blank tile
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

# Generate neighboring states
def neighbors(state):
    x, y = find_blank(state)
    moves = [(-1,0), (1,0), (0,-1), (0,1)]
    result = []

    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            result.append(new_state)

    return result

# Convert list to tuple (for visited set)
def to_tuple(state):
    return tuple(tuple(row) for row in state)

# Print puzzle
def print_state(state):
    for row in state:
        print(row)
    print()

# A* Search
def a_star(start):
    pq = PriorityQueue()

    # (f, g, state)
    pq.put((heuristic(start), 0, start))

    visited = set()

    while not pq.empty():
        f, g, current = pq.get()

        if to_tuple(current) in visited:
            continue

        visited.add(to_tuple(current))

        print("g =", g, " h =", heuristic(current), " f =", f)
        print_state(current)

        if current == goal:
            print("Goal State Reached!")
            return

        for next_state in neighbors(current):
            if to_tuple(next_state) not in visited:
                new_g = g + 1
                new_h = heuristic(next_state)
                new_f = new_g + new_h
                pq.put((new_f, new_g, next_state))

    print("No solution found.")

# Initial State
start = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

a_star(start)