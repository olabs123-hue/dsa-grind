# ======================================
# LeetCode Problem: longest increasing subsequence
# Language: python3
# Link: https://leetcode.com/problems/longest-increasing-subsequence/
# Synced by: LinkCode
# Date: 12/24/2026, 6:46:42 PM
# ======================================


from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []

        for num in nums:
            i = bisect_left(tails, num)

            if i == len(tails):
                tails.append(num)
            else:
                tails[i] = num

        return len(tails)