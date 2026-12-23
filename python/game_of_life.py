# ======================================
# LeetCode Problem: game of life
# Language: python3
# Link: https://leetcode.com/problems/game-of-life/
# Synced by: LinkCode
# Date: 12/23/2026, 5:02:14 PM
# ======================================


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        rows, cols = len(board), len(board[0])

        for r in range(rows):
            for c in range(cols):
                live = 0

                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0:
                            continue

                        nr, nc = r + dr, c + dc

                        if 0 <= nr < rows and 0 <= nc < cols:
                            if abs(board[nr][nc]) == 1:
                                live += 1

                if board[r][c] == 1:
                    if live < 2 or live > 3:
                        board[r][c] = -1

                elif live == 3:
                    board[r][c] = 2

        for r in range(rows):
            for c in range(cols):
                board[r][c] = 1 if board[r][c] > 0 else 0