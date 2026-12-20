# ======================================
# LeetCode Problem: invert binary tree
# Language: python3
# Link: https://leetcode.com/problems/invert-binary-tree/
# Synced by: LinkCode
# Date: 12/20/2026, 6:18:45 AM
# ======================================


from typing import Optional

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:
            return None

        root.left, root.right = (
            self.invertTree(root.right),
            self.invertTree(root.left)
        )

        return root