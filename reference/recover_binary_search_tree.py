# ======================================
# LeetCode Problem: recover binary search tree
# Language: python3
# Link: https://leetcode.com/problems/recover-binary-search-tree/
# Synced by: LinkCode
# Date: 12/1/2026, 11:50:51 AM
# ======================================


class Solution:
    def recoverTree(self, root: Optional[TreeNode]) -> None:
        stack = []
        current = root
        prev = first = second = None

        while current or stack:
            while current:
                stack.append(current)
                current = current.left

            current = stack.pop()

            if prev and prev.val > current.val:
                if first is None:
                    first = prev

                second = current

            prev = current
            current = current.right

        if first and second:
            first.val, second.val = second.val, first.val