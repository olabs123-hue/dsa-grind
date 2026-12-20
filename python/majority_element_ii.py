# ======================================
# LeetCode Problem: majority element ii
# Language: python3
# Link: https://leetcode.com/problems/majority-element-ii/
# Synced by: LinkCode
# Date: 12/20/2026, 2:25:52 PM
# ======================================


class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        candidate1 = candidate2 = None
        count1 = count2 = 0

        for num in nums:
            if num == candidate1:
                count1 += 1
            elif num == candidate2:
                count2 += 1
            elif count1 == 0:
                candidate1 = num
                count1 = 1
            elif count2 == 0:
                candidate2 = num
                count2 = 1
            else:
                count1 -= 1
                count2 -= 1

        result = []

        for candidate in (candidate1, candidate2):
            if nums.count(candidate) > len(nums) // 3:
                result.append(candidate)

        return result