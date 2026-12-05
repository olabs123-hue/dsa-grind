# ======================================
# LeetCode Problem: binary tree preorder traversal
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-preorder-traversal/
# Synced by: LinkCode
# Date: 12/5/2026, 5:10:57 PM
# ======================================


class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        result = []
        stack = [root]

        while stack:
            node = stack.pop()
            result.append(node.val)

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

        return result