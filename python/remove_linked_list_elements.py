# ======================================
# LeetCode Problem: remove linked list elements
# Language: python3
# Link: https://leetcode.com/problems/remove-linked-list-elements/
# Synced by: LinkCode
# Date: 12/15/2026, 11:28:09 AM
# ======================================


from typing import Optional

class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode(0)
        dummy.next = head
        current = dummy

        while current.next:
            if current.next.val == val:
                current.next = current.next.next
            else:
                current = current.next

        return dummy.next