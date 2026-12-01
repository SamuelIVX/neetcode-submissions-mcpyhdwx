class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 2-Variable Version

        if len(cost) == 2: return min(cost)

        n = len(cost)
        first = cost[0]
        second = cost[1]
        min_cost = 0

        for i in range(2, n):
            min_cost = min(first, second) + cost[i]
            first = second
            second = min_cost

        return min(first, second)