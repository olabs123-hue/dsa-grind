# ======================================
# LeetCode Problem: linked list cycle
# Language: python3
# Link: https://leetcode.com/problems/linked-list-cycle/
# Synced by: LinkCode
# Date: 12/5/2026, 12:55:09 AM
# ======================================


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                return True

        return False