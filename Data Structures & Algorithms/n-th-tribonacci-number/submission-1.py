class Solution:
    def tribonacci(self, n: int) -> int:
        # Variable Version

        if n == 0: return 0
        if n == 1 or n == 2: return 1
        if n == 3: return 2

        first = 1
        second = 1
        third = 2
        curr = 0

        for i in range(4, n+1):
            curr = first + second + third
            first = second
            second = third
            third = curr
        
        return third