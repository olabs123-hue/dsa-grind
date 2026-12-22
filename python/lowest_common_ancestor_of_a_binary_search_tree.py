# ======================================
# LeetCode Problem: lowest common ancestor of a binary search tree
# Language: python3
# Link: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/
# Synced by: LinkCode
# Date: 12/22/2026, 5:52:23 AM
# ======================================


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode',
                             p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        while root:
            if p.val < root.val and q.val < root.val:
                root = root.left
            elif p.val > root.val and q.val > root.val:
                root = root.right
            else:
                return root