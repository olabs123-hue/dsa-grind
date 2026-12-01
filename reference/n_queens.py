# ======================================
# LeetCode Problem: n queens
# Language: python3
# Link: https://leetcode.com/problems/n-queens/
# Synced by: LinkCode
# Date: 12/1/2026, 3:22:33 AM
# ======================================


class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result = []
        cols = set()
        diag1 = set()      # row - col is constant along "\" diagonals
        diag2 = set()      # row + col is constant along "/" diagonals
        queens = [0] * n   # queens[row] = column of the queen in that row

        def backtrack(row):
            if row == n:
                board = ['.' * c + 'Q' + '.' * (n - c - 1) for c in queens]
                result.append(board)
                return

            for col in range(n):
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue

                # Place a queen
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                queens[row] = col

                backtrack(row + 1)

                # Undo the placement
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)

        backtrack(0)
        return result