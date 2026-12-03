def depth_limited_search(graph, node, goal, limit, path):

    if node == goal:
        return path + [node]

    if limit <= 0:
        return None

    for neighbor in graph[node]:
        if neighbor not in path:
            result = depth_limited_search(
                graph, neighbor, goal, limit - 1, path + [node]
            )

            if result is not None:
                return result

    return None


def iterative_deepening_search(graph, start, goal):

    depth = 0

    while True:
        print("\nSearching at depth:", depth)

        result = depth_limited_search(
            graph, start, goal, depth, []
        )

        if result is not None:
            return result

        depth += 1


graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

start = input("Enter start node: ").upper()
goal = input("Enter goal node: ").upper()

if start not in graph or goal not in graph:
    print("Invalid start or goal node!")
else:
    result = iterative_deepening_search(graph, start, goal)

    print("\nGoal found!")
    print("Path:", " -> ".join(result))
    print("Depth:", len(result) - 1)