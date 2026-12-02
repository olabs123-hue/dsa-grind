# ======================================
# LeetCode Problem: construct binary tree from preorder and inorder traversal
# Language: python3
# Link: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/
# Synced by: LinkCode
# Date: 12/2/2026, 7:38:43 PM
# ======================================


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        positions = {val: i for i, val in enumerate(inorder)}
        pre_index = 0

        def build(left, right):
            nonlocal pre_index

            if left > right:
                return None

            root_val = preorder[pre_index]
            pre_index += 1

            root = TreeNode(root_val)
            mid = positions[root_val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)