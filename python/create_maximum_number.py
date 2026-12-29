# ======================================
# LeetCode Problem: create maximum number
# Language: python3
# Link: https://leetcode.com/problems/create-maximum-number/
# Synced by: LinkCode
# Date: 12/29/2026, 4:43:57 PM
# ======================================


class Solution:
    def maxNumber(self, nums1: List[int], nums2: List[int], k: int) -> List[int]:

        def pick(nums, length):
            stack = []
            drop = len(nums) - length

            for num in nums:
                while drop and stack and stack[-1] < num:
                    stack.pop()
                    drop -= 1

                stack.append(num)

            return stack[:length]

        def merge(a, b):
            result = []

            while a or b:
                if a > b:
                    result.append(a.pop(0))
                else:
                    result.append(b.pop(0))

            return result

        best = []

        for i in range(max(0, k - len(nums2)),
                       min(k, len(nums1)) + 1):

            a = pick(nums1, i)
            b = pick(nums2, k - i)

            best = max(best, merge(a, b))

        return best