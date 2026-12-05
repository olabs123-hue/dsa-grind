# ======================================
# LeetCode Problem: linked list cycle ii
# Language: python3
# Link: https://leetcode.com/problems/linked-list-cycle-ii/
# Synced by: LinkCode
# Date: 12/5/2026, 1:20:49 AM
# ======================================


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        slow = head
        fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow == fast:
                slow = head

                while slow != fast:
                    slow = slow.next
                    fast = fast.next

                return slow

        return None