class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1: return 1
        if n == 2: return 2

        # dp = [0] * n
        # dp[0] = 1
        # dp[1] = 2

        first = 1
        second = 2

        # 1, 2, 3 , 4
        for i in range(2, n):
            temp = second  # 2, 3
            second = first + second # second = 3, 5
            first = temp # 2, 3

            # dp[i] = dp[i-1] + dp[i-2]

        return second