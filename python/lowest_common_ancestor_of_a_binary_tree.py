# ======================================
# LeetCode Problem: lowest common ancestor of a binary tree
# Language: python3
# Link: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/
# Synced by: LinkCode
# Date: 12/22/2026, 6:05:31 AM
# ======================================


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode',
                             p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left if left else right