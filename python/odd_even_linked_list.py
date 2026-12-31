# ======================================
# LeetCode Problem: odd even linked list
# Language: python3
# Link: https://leetcode.com/problems/odd-even-linked-list/
# Synced by: LinkCode
# Date: 12/31/2026, 3:33:14 PM
# ======================================


class Solution:
    def oddEvenList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        odd = head
        even = head.next
        even_head = even

        while even and even.next:
            odd.next = even.next
            odd = odd.next

            even.next = odd.next
            even = even.next

        odd.next = even_head

        return head