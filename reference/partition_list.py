# ======================================
# LeetCode Problem: partition list
# Language: python3
# Link: https://leetcode.com/problems/partition-list/
# Synced by: LinkCode
# Date: 12/1/2026, 11:42:36 AM
# ======================================


class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        smaller = ListNode(0)
        greater = ListNode(0)

        left = smaller
        right = greater

        while head:
            if head.val < x:
                left.next = head
                left = left.next
            else:
                right.next = head
                right = right.next

            head = head.next

        right.next = None
        left.next = greater.next

        return smaller.next