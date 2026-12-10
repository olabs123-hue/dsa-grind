# ======================================
# LeetCode Problem: maximum gap
# Language: python3
# Link: https://leetcode.com/problems/maximum-gap/
# Synced by: LinkCode
# Date: 12/10/2026, 1:29:42 AM
# ======================================


from typing import List

class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        n = len(nums)

        if n < 2:
            return 0

        minimum = min(nums)
        maximum = max(nums)

        if minimum == maximum:
            return 0

        bucket_size = max(
            1, (maximum - minimum + n - 2) // (n - 1)
        )

        bucket_count = (maximum - minimum) // bucket_size + 1

        bucket_min = [float('inf')] * bucket_count
        bucket_max = [float('-inf')] * bucket_count

        for num in nums:
            index = (num - minimum) // bucket_size

            bucket_min[index] = min(bucket_min[index], num)
            bucket_max[index] = max(bucket_max[index], num)

        max_gap = 0
        prev_max = minimum

        for i in range(bucket_count):
            if bucket_min[i] == float('inf'):
                continue

            max_gap = max(max_gap, bucket_min[i] - prev_max)
            prev_max = bucket_max[i]

        return max_gap