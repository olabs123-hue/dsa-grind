# ======================================
# LeetCode Problem: reverse linked list ii
# Language: python3
# Link: https://leetcode.com/problems/reverse-linked-list-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 11:46:14 AM
# ======================================


class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        for _ in range(left - 1):
            prev = prev.next

        current = prev.next

        for _ in range(right - left):
            temp = current.next
            current.next = temp.next
            temp.next = prev.next
            prev.next = temp

        return dummy.next