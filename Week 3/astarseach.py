def a_star(graph, start, goal, h):

    open_list = [(h[start], 0, start, [start])]
    closed_list = set()

    while open_list:

        open_list.sort()
        f, g, current, path = open_list.pop(0)

        if current == goal:
            return path, g

        if current in closed_list:
            continue

        closed_list.add(current)

        for neighbor, cost in graph[current]:

            if neighbor not in closed_list:
                new_g = g + cost
                new_f = new_g + h[neighbor]

                open_list.append(
                    (new_f, new_g, neighbor, path + [neighbor])
                )

    return None, None


graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 4)],
    'F': [('G', 2)],
    'G': []
}

h = {
    'A': 5,
    'B': 4,
    'C': 4,
    'D': 2,
    'E': 2,
    'F': 1,
    'G': 0
}

start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid node!")

else:
    path, cost = a_star(graph, start, goal, h)

    if path:
        print("\nPath found:", " -> ".join(path))
        print("Total cost:", cost)
    else:
        print("No path found!")