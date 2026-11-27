from functools import lru_cache

def lcsq_naive(s1: str, s2: str, i: int, j: int) -> int:
    if i == 0 or j == 0:
        return 0
    if s1[i - 1] == s2[j - 1]:
        return 1 + lcsq_naive(s1, s2, i - 1, j - 1)
    return max(lcsq_naive(s1, s2, i - 1, j), lcsq_naive(s1, s2, i, j - 1))

def lcsq_memo(s1: str, s2: str) -> int:
    @lru_cache(maxsize=None)
    def dp(i: int, j: int) -> int:
        if i == 0 or j == 0:
            return 0
        if s1[i - 1] == s2[j - 1]:
            return 1 + dp(i - 1, j - 1)
        return max(dp(i - 1, j), dp(i, j - 1))
    return dp(len(s1), len(s2))

def lcsq_tab(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[m][n]