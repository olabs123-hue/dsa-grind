# ======================================
# LeetCode Problem: sum root to leaf numbers
# Language: python3
# Link: https://leetcode.com/problems/sum-root-to-leaf-numbers/
# Synced by: LinkCode
# Date: 12/4/2026, 7:11:45 AM
# ======================================


class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:

        def dfs(node, current):
            if not node:
                return 0

            current = current * 10 + node.val

            if not node.left and not node.right:
                return current

            return dfs(node.left, current) + dfs(node.right, current)

        return dfs(root, 0)