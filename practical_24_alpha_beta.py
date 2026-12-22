# Practical 24: Alpha-Beta Pruning
def alphabeta(node, maximizing, alpha=float("-inf"), beta=float("inf")):
    if isinstance(node, int):
        print("Checking leaf:", node)
        return node
    best = float("-inf") if maximizing else float("inf")
    for child in node:
        value = alphabeta(child, not maximizing, alpha, beta)
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if alpha >= beta:
            break
    return best

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
print("Optimal value:", alphabeta(tree, True))
