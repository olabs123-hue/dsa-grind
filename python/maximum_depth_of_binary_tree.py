# ======================================
# LeetCode Problem: maximum depth of binary tree
# Language: python3
# Link: https://leetcode.com/problems/maximum-depth-of-binary-tree/
# Synced by: LinkCode
# Date: 12/2/2026, 4:49:52 PM
# ======================================


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        return 1 + max(
            self.maxDepth(root.left),
            self.maxDepth(root.right)
        )