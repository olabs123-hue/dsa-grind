# ======================================
# LeetCode Problem: pascals triangle ii
# Language: python3
# Link: https://leetcode.com/problems/pascals-triangle-ii/
# Synced by: LinkCode
# Date: 12/3/2026, 9:43:07 AM
# ======================================


class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        row = [1] * (rowIndex + 1)

        for i in range(2, rowIndex + 1):
            for j in range(i - 1, 0, -1):
                row[j] += row[j - 1]

        return row