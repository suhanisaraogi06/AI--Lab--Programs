
# Alpha-Beta Pruning Algorithm

def alpha_beta(depth, node, is_maximizing,
               values, alpha, beta, max_depth):

    # Base condition: Leaf node
    if depth == max_depth:
        return values[node]

    if is_maximizing:
        best = float('-inf')

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta,
                max_depth
            )

            best = max(best, value)
            alpha = max(alpha, best)

            # Alpha-Beta pruning
            if beta <= alpha:
                print("Pruned a branch at node", node)
                break

        return best

    else:
        best = float('inf')

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta,
                max_depth
            )

            best = min(best, value)
            beta = min(beta, best)

            # Alpha-Beta pruning
            if beta <= alpha:
                print("Pruned a branch at node", node)
                break

        return best


# Leaf node values
values = [3, 5, 6, 9, 1, 2, 0, -1]

max_depth = 3

print("Leaf Node Values:", values)

result = alpha_beta(
    0,
    0,
    True,
    values,
    float('-inf'),
    float('inf'),
    max_depth
)

print("\nOptimal Value:", result)
