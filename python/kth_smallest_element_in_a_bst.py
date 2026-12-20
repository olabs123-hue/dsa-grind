# ======================================
# LeetCode Problem: kth smallest element in a bst
# Language: python3
# Link: https://leetcode.com/problems/kth-smallest-element-in-a-bst/
# Synced by: LinkCode
# Date: 12/20/2026, 5:41:00 PM
# ======================================


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        stack = []

        while root or stack:
            while root:
                stack.append(root)
                root = root.left

            root = stack.pop()
            k -= 1

            if k == 0:
                return root.val

            root = root.right