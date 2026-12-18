# ======================================
# LeetCode Problem: contains duplicate iii
# Language: python3
# Link: https://leetcode.com/problems/contains-duplicate-iii/
# Synced by: LinkCode
# Date: 12/18/2026, 5:08:00 PM
# ======================================


from typing import List

class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: List[int], indexDiff: int, valueDiff: int
    ) -> bool:

        buckets = {}
        width = valueDiff + 1

        for i, num in enumerate(nums):
            bucket_id = num // width

            if bucket_id in buckets:
                return True

            if bucket_id - 1 in buckets:
                if abs(num - buckets[bucket_id - 1]) <= valueDiff:
                    return True

            if bucket_id + 1 in buckets:
                if abs(num - buckets[bucket_id + 1]) <= valueDiff:
                    return True

            buckets[bucket_id] = num

            if i >= indexDiff:
                old_bucket = nums[i - indexDiff] // width
                del buckets[old_bucket]

        return False