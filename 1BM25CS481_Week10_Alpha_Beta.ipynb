
def alpha_beta(values, start, end, maximizing, alpha, beta):

    if start == end:
        return values[start]

    mid = (start + end) // 2

    if maximizing:
        best = float('-inf')

        for left, right in [(start, mid), (mid + 1, end)]:
            val = alpha_beta(values, left, right, False, alpha, beta)

            best = max(best, val)
            alpha = max(alpha, best)

            if alpha >= beta:
                print("Pruned:", values[left:right + 1])
                break

        return best

    else:
        best = float('inf')

        for left, right in [(start, mid), (mid + 1, end)]:
            val = alpha_beta(values, left, right, True, alpha, beta)

            best = min(best, val)
            beta = min(beta, best)

            if alpha >= beta:
                print("Pruned:", values[left:right + 1])
                break

        return best


while True:
    try:
        n = int(input("Enter number of leaf nodes: "))

        if n > 0 and (n & (n - 1)) == 0:
            break

        print("Error: Enter a power of 2 number.")

    except ValueError:
        print("Error: Enter an integer.")


while True:
    try:
        values = list(map(int, input("Enter leaf node values: ").split()))

        if len(values) == n:
            break

        print("Error: Enter exactly", n, "values.")

    except ValueError:
        print("Error: Enter integers only.")


print("\nLeaf Node Values:")
print(values)

print("\nApplying Alpha-Beta Pruning...\n")

result = alpha_beta(
    values,
    0,
    n - 1,
    True,
    float('-inf'),
    float('inf')
)

print("\nOptimal value at root:", result)
