# ======================================
# LeetCode Problem: count complete tree nodes
# Language: python3
# Link: https://leetcode.com/problems/count-complete-tree-nodes/
# Synced by: LinkCode
# Date: 12/19/2026, 7:57:01 AM
# ======================================


from typing import Optional

class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        left = right = root
        left_height = right_height = 0

        while left:
            left_height += 1
            left = left.left

        while right:
            right_height += 1
            right = right.right

        if left_height == right_height:
            return (1 << left_height) - 1

        return (
            1
            + self.countNodes(root.left)
            + self.countNodes(root.right)
        )