# ======================================
# LeetCode Problem: convert sorted list to binary search tree
# Language: python3
# Link: https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/
# Synced by: LinkCode
# Date: 12/2/2026, 10:22:42 PM
# ======================================


class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        n = 0
        current = head

        while current:
            n += 1
            current = current.next

        def build(left, right):
            nonlocal head

            if left > right:
                return None

            mid = (left + right) // 2

            left_subtree = build(left, mid - 1)

            root = TreeNode(head.val)
            head = head.next

            root.left = left_subtree
            root.right = build(mid + 1, right)

            return root

        return build(0, n - 1)    