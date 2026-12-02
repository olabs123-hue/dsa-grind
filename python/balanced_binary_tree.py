# ======================================
# LeetCode Problem: balanced binary tree
# Language: python3
# Link: https://leetcode.com/problems/balanced-binary-tree/
# Synced by: LinkCode
# Date: 12/2/2026, 10:27:59 PM
# ======================================


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def dfs(node):
            if not node:
                return 0

            left = dfs(node.left)
            if left == -1:
                return -1

            right = dfs(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return 1 + max(left, right)

        return dfs(root) != -1