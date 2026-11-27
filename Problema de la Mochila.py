from functools import lru_cache

def knapsack_naive(weights: list[int], values: list[int], capacity: int, n: int) -> int:
    if n == 0 or capacity == 0:
        return 0
    if weights[n - 1] > capacity:
        return knapsack_naive(weights, values, capacity, n - 1)
    include = values[n - 1] + knapsack_naive(weights, values, capacity - weights[n - 1], n - 1)
    exclude = knapsack_naive(weights, values, capacity, n - 1)
    return max(include, exclude)

def knapsack_memo(weights: list[int], values: list[int], capacity: int) -> int:
    @lru_cache(maxsize=None)
    def dp(n: int, cap: int) -> int:
        if n == 0 or cap == 0:
            return 0
        if weights[n - 1] > cap:
            return dp(n - 1, cap)
        return max(
            values[n - 1] + dp(n - 1, cap - weights[n - 1]),
            dp(n - 1, cap)
        )
    return dp(len(weights), capacity)

def knapsack_tab(weights: list[int], values: list[int], capacity: int) -> int:
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][capacity]