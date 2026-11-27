from functools import lru_cache

def coin_change_naive(coins: list[int], amount: int) -> int:
    def solve(rem: int) -> float:
        if rem == 0:
            return 0
        if rem < 0:
            return float('inf')
        min_coins = float('inf')
        for coin in coins:
            res = solve(rem - coin)
            if res != float('inf'):
                min_coins = min(min_coins, res + 1)
        return min_coins

    ans = solve(amount)
    return int(ans) if ans != float('inf') else -1

def coin_change_memo(coins: list[int], amount: int) -> int:
    @lru_cache(maxsize=None)
    def solve(rem: int) -> float:
        if rem == 0:
            return 0
        if rem < 0:
            return float('inf')
        min_coins = float('inf')
        for coin in coins:
            res = solve(rem - coin)
            if res != float('inf'):
                min_coins = min(min_coins, res + 1)
        return min_coins

    ans = solve(amount)
    return int(ans) if ans != float('inf') else -1

def coin_change_tab(coins: list[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if a - coin >= 0:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return int(dp[amount]) if dp[amount] != float('inf') else -1