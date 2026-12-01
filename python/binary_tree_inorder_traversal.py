# ======================================
# LeetCode Problem: binary tree inorder traversal
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-inorder-traversal/
# Synced by: LinkCode
# Date: 12/1/2026, 11:46:50 AM
# ======================================


class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        result = []
        stack = []
        current = root

        while current or stack:
            while current:
                stack.append(current)
                current = current.left

            current = stack.pop()
            result.append(current.val)
            current = current.right

        return result