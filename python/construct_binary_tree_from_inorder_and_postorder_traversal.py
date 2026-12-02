# ======================================
# LeetCode Problem: construct binary tree from inorder and postorder traversal
# Language: python3
# Link: https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/
# Synced by: LinkCode
# Date: 12/2/2026, 7:50:27 PM
# ======================================


class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        positions = {val: i for i, val in enumerate(inorder)}
        post_index = len(postorder) - 1

        def build(left, right):
            nonlocal post_index

            if left > right:
                return None

            root_val = postorder[post_index]
            post_index -= 1

            root = TreeNode(root_val)
            mid = positions[root_val]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)