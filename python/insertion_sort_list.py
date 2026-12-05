# ======================================
# LeetCode Problem: insertion sort list
# Language: python3
# Link: https://leetcode.com/problems/insertion-sort-list/
# Synced by: LinkCode
# Date: 12/5/2026, 11:28:07 PM
# ======================================


class Solution:
    def insertionSortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        dummy = ListNode(0)
        dummy.next = head

        last_sorted = head
        current = head.next

        while current:
            if current.val >= last_sorted.val:
                last_sorted = current
            else:
                prev = dummy

                while prev.next.val <= current.val:
                    prev = prev.next

                last_sorted.next = current.next
                current.next = prev.next
                prev.next = current

            current = last_sorted.next

        return dummy.next