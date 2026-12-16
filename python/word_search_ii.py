# ======================================
# LeetCode Problem: word search ii
# Language: python3
# Link: https://leetcode.com/problems/word-search-ii/
# Synced by: LinkCode
# Date: 12/16/2026, 1:05:43 PM
# ======================================


from typing import List

class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()

        # Build the Trie
        for word in words:
            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.word = word

        rows, cols = len(board), len(board[0])
        result = []

        def dfs(r, c, parent):
            char = board[r][c]

            if char not in parent.children:
                return

            node = parent.children[char]

            # Complete word found
            if node.word is not None:
                result.append(node.word)
                node.word = None

            # Mark cell as visited
            board[r][c] = "#"

            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] in node.children:
                        dfs(nr, nc, node)

            # Restore cell
            board[r][c] = char

            # Prune unnecessary Trie branches
            if not node.children and node.word is None:
                del parent.children[char]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return result