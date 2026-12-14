def matrix_chain_order(p):
    n = len(p) - 1
    m = [[0] * (n + 1) for _ in range(n + 1)]
    s = [[0] * (n + 1) for _ in range(n + 1)]
    for L in range(2, n + 1):
        for i in range(1, n - L + 2):
            j = i + L - 1
            m[i][j] = float('inf')
            for k in range(i, j):
                cost = (m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j])
                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k
    return m, s
def print_optimal(s, i, j):
    if i == j:
        return "A" + str(i)
    k = s[i][j]
    left = print_optimal(s, i, k)
    right = print_optimal(s, k + 1, j)
    return "(" + left + " x " + right + ")"
p = [30, 35, 15, 5, 10, 20, 25]
m, s = matrix_chain_order(p)
n = len(p) - 1
print("Minimum Multiplication Cost:", m[1][n])
print("Optimal Parenthesization:",
      print_optimal(s, 1, n))
print("\nCost Table:")
for i in range(1, n + 1):
    print(m[i][1:n + 1])
print("\nSplit Table:")
for i in range(1, n + 1):
    print(s[i][1:n + 1])