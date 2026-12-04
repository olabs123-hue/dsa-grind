# ======================================
# LeetCode Problem: surrounded regions
# Language: python3
# Link: https://leetcode.com/problems/surrounded-regions/
# Synced by: LinkCode
# Date: 12/4/2026, 7:19:57 AM
# ======================================


from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board:
            return

        m, n = len(board), len(board[0])
        queue = deque()

        def mark(r, c):
            if 0 <= r < m and 0 <= c < n and board[r][c] == "O":
                board[r][c] = "T"
                queue.append((r, c))

        for r in range(m):
            mark(r, 0)
            mark(r, n - 1)

        for c in range(n):
            mark(0, c)
            mark(m - 1, c)

        while queue:
            r, c = queue.popleft()

            mark(r + 1, c)
            mark(r - 1, c)
            mark(r, c + 1)
            mark(r, c - 1)

        for r in range(m):
            for c in range(n):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"