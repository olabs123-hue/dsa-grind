# ======================================
# LeetCode Problem: binary tree maximum path sum
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-maximum-path-sum/
# Synced by: LinkCode
# Date: 12/4/2026, 1:07:27 AM
# ======================================


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        max_sum = float('-inf')

        def dfs(node):
            nonlocal max_sum

            if not node:
                return 0

            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            current_sum = node.val + left + right

            max_sum = max(max_sum, current_sum)

            return node.val + max(left, right)

        dfs(root)

        return max_sum