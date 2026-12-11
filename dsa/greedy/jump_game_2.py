# https://leetcode.com/problems/jump-game-ii/description/

from functools import cache

# top down
class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        
        @cache
        def solve(i):
            if i == n-1:
                return 0
            
            if i >= n:
                return float("inf")
            
            ans = float("inf")
            for v in range(1,nums[i]+1):
                if i + v < n:
                    ans = min(1 + solve(i + v), ans)
            return ans
        
        return solve(0)


# bottom up
class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        min_steps = [float("inf")]*n
        min_steps[0] = 0
        for i in range(n):
            for j in range(i+1, i+nums[i]+1):
                # print(j)
                if j < n:
                    min_steps[j] = min(min_steps[j], min_steps[i]+1)

        return min_steps[n-1]


# smart greedy approach
# https://www.youtube.com/watch?v=7SBVnw7GSTk
class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)
        l = 0
        r = 0
        jumps = 0

        while r < n - 1:
            farthest = 0
            for i in range(l, r+1):
                farthest = max(farthest, i + nums[i])
            
            jumps += 1
            l = r + 1
            r = farthest
        
        return jumps