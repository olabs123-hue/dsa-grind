# ======================================
# LeetCode Problem: flatten binary tree to linked list
# Language: python3
# Link: https://leetcode.com/problems/flatten-binary-tree-to-linked-list/
# Synced by: LinkCode
# Date: 12/3/2026, 9:19:49 AM
# ======================================


class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        current = root

        while current:
            if current.left:
                predecessor = current.left

                while predecessor.right:
                    predecessor = predecessor.right

                predecessor.right = current.right
                current.right = current.left
                current.left = None

            current = current.right