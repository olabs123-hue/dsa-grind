# ======================================
# LeetCode Problem: remove nth node from end of list
# Language: python3
# Link: https://leetcode.com/problems/remove-nth-node-from-end-of-list/
# Synced by: LinkCode
# Date: 11/30/2026, 8:50:05 PM
# ======================================


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        fast = slow = dummy

        # Move fast n + 1 steps ahead, so the gap between fast and slow is n nodes
        for _ in range(n + 1):
            fast = fast.next

        # Move both until fast falls off the end
        while fast:
            fast = fast.next
            slow = slow.next

        # slow is now just before the node to remove
        slow.next = slow.next.next

        return dummy.next