# ======================================
# LeetCode Problem: binary tree postorder traversal
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-postorder-traversal/
# Synced by: LinkCode
# Date: 12/5/2026, 8:59:46 PM
# ======================================


class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        result = []
        stack = [root]

        while stack:
            node = stack.pop()
            result.append(node.val)

            if node.left:
                stack.append(node.left)

            if node.right:
                stack.append(node.right)

        return result[::-1]