from functools import lru_cache

def lcs_sub_naive(s1: str, s2: str, i: int, j: int, count: int) -> int:
    if i == 0 or j == 0:
        return count
    current = count
    if s1[i - 1] == s2[j - 1]:
        current = lcs_sub_naive(s1, s2, i - 1, j - 1, count + 1)
    return max(
        current,
        lcs_sub_naive(s1, s2, i - 1, j, 0),
        lcs_sub_naive(s1, s2, i, j - 1, 0)
    )

def lcs_sub_memo(s1: str, s2: str) -> int:
    # Memoizamos el sufijo común más largo que termina en (i, j)
    @lru_cache(maxsize=None)
    def suffix(i: int, j: int) -> int:
        if i == 0 or j == 0 or s1[i - 1] != s2[j - 1]:
            return 0
        return 1 + suffix(i - 1, j - 1)

    max_len = 0
    for i in range(1, len(s1) + 1):
        for j in range(1, len(s2) + 1):
            max_len = max(max_len, suffix(i, j))
    return max_len

def lcs_sub_tab(s1: str, s2: str) -> int:
    m, n = len(s1), len(s2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_len = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
                max_len = max(max_len, dp[i][j])
            else:
                dp[i][j] = 0
    return max_len