# ======================================
# LeetCode Problem: remove duplicates from sorted list
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-list/
# Synced by: LinkCode
# Date: 12/1/2026, 11:40:48 AM
# ======================================


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head

        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next

        return head