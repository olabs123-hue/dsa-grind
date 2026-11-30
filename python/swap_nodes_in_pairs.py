# ======================================
# LeetCode Problem: swap nodes in pairs
# Language: python3
# Link: https://leetcode.com/problems/swap-nodes-in-pairs/
# Synced by: LinkCode
# Date: 11/30/2026, 8:52:44 PM
# ======================================


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            first = prev.next
            second = prev.next.next

            # Swap the pair
            first.next = second.next
            second.next = first
            prev.next = second

            # Move prev to the end of the swapped pair
            prev = first

        return dummy.next
        