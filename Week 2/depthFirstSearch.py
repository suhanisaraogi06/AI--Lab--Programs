def dfs(start, goal):
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path + [state]

        if state in visited:
            continue

        visited.add(state)

        zero = state.index(0)
        row, col = divmod(zero, 3)

        moves = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        for dr, dc in moves:
            nr, nc = row + dr, col + dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                new_pos = nr * 3 + nc
                new_state = list(state)

                new_state[zero], new_state[new_pos] = (
                    new_state[new_pos], new_state[zero]
                )

                new_state = tuple(new_state)

                if new_state not in visited:
                    stack.append((new_state, path + [state]))

    return None


def display(solution):
    if solution is None:
        print("No solution found!")
        return

    for step, state in enumerate(solution):
        print("\nStep", step)
        for i in range(0, 9, 3):
            print(state[i:i+3])


start = tuple(map(int, input("Enter initial state (9 numbers): ").split()))
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

if len(start) != 9 or set(start) != set(range(9)):
    print("Invalid puzzle!")
else:
    print("\nSolving 8 Puzzle using DFS...")
    solution = dfs(start, goal)
    display(solution)