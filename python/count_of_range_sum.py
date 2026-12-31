# ======================================
# LeetCode Problem: count of range sum
# Language: python3
# Link: https://leetcode.com/problems/count-of-range-sum/
# Synced by: LinkCode
# Date: 12/31/2026, 2:42:56 AM
# ======================================


class Solution:
    def countRangeSum(self, nums: List[int], lower: int, upper: int) -> int:
        prefix = [0]

        for num in nums:
            prefix.append(prefix[-1] + num)

        def merge_sort(left, right):
            if right - left <= 1:
                return 0

            mid = (left + right) // 2

            count = merge_sort(left, mid)
            count += merge_sort(mid, right)

            low = high = mid

            for i in range(left, mid):
                while low < right and prefix[low] - prefix[i] < lower:
                    low += 1

                while high < right and prefix[high] - prefix[i] <= upper:
                    high += 1

                count += high - low

            prefix[left:right] = sorted(prefix[left:right])

            return count

        return merge_sort(0, len(prefix))