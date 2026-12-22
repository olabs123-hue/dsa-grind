# ======================================
# LeetCode Problem: sliding window maximum
# Language: python3
# Link: https://leetcode.com/problems/sliding-window-maximum/
# Synced by: LinkCode
# Date: 12/22/2026, 8:17:20 AM
# ======================================


from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        result = []

        for i in range(len(nums)):
            while q and q[0] <= i - k:
                q.popleft()

            while q and nums[q[-1]] <= nums[i]:
                q.pop()

            q.append(i)

            if i >= k - 1:
                result.append(nums[q[0]])

        return result