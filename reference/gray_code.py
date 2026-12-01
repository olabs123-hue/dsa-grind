# ======================================
# LeetCode Problem: gray code
# Language: python3
# Link: https://leetcode.com/problems/gray-code/
# Synced by: LinkCode
# Date: 12/1/2026, 11:44:09 AM
# ======================================


class Solution:
    def grayCode(self, n: int) -> List[int]:
        return [i ^ (i >> 1) for i in range(1 << n)]