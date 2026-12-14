class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(grid):
            dp = [row[:] for row in grid]
            ans = 0

            for i in range(m - 2, -1, -1):
                for j in range(1, n - 1):
                    if dp[i][j] == 1:
                        dp[i][j] = 1 + min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        ) if grid[i][j] == 1 else 0

                        ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])