# https://leetcode.com/problems/jump-game/description/
from functools import cache

# top down
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)

        @cache
        def solve(i):
            if i == n - 1:
                return True

            if i >= n:
                return False
            
            if nums[i] == 0:
                return False

            for val in range(1, nums[i] + 1):
                if solve(i+val):
                    return True

            return False
        
        return solve(0)

# bottom up
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n = len(nums)
        # State representation:
        # if dp[i] = True then we can reach till i from 0th index
        # if false we cannot reach till i from 0th index
        dp = [False]*n
        dp[0] = True

        for i in range(1,n):
            for j in range(i-1, -1, -1):
                if dp[j] == True and j + nums[j] >= i:
                    dp[i] = True
                    break
        
        return dp[n-1]

# smartest approach
# greedy
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        # smartest
        # The approach is when we start at 0th index
        # The maxReachable index from 0 is 0 + nums[0]
        # Iterating i from 0 to n if we get i > maxReachable means we can reach i from 
        # previous indexes
        # if we can reach i then we have to update maxReachable to max(maxReachable, i + nums[i])
        # if the for looping is completed we reached the n-1th index so return True
        n = len(nums)
        maxReachable = 0

        for i in range(n):
            if i > maxReachable:
                return False
            maxReachable = max(maxReachable, i + nums[i])
        
        return True