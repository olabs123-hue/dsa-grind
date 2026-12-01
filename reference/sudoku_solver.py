# ======================================
# LeetCode Problem: sudoku solver
# Language: python3
# Link: https://leetcode.com/problems/sudoku-solver/
# Synced by: LinkCode
# Date: 12/1/2026, 3:15:06 AM
# ======================================


class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []

        # Record what's already placed, and where the empty cells are
        for r in range(9):
            for c in range(9):
                val = board[r][c]
                if val == '.':
                    empty.append((r, c))
                else:
                    rows[r].add(val)
                    cols[c].add(val)
                    boxes[(r // 3) * 3 + c // 3].add(val)

        def backtrack(index):
            if index == len(empty):
                return True  # every empty cell is filled

            r, c = empty[index]
            b = (r // 3) * 3 + c // 3

            for digit in '123456789':
                if digit in rows[r] or digit in cols[c] or digit in boxes[b]:
                    continue

                # Place the digit
                board[r][c] = digit
                rows[r].add(digit)
                cols[c].add(digit)
                boxes[b].add(digit)

                if backtrack(index + 1):
                    return True

                # Undo the placement
                board[r][c] = '.'
                rows[r].remove(digit)
                cols[c].remove(digit)
                boxes[b].remove(digit)

            return False  # no digit worked here; backtrack

        backtrack(0)