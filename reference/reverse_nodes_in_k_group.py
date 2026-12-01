# ======================================
# LeetCode Problem: reverse nodes in k group
# Language: python3
# Link: https://leetcode.com/problems/reverse-nodes-in-k-group/
# Synced by: LinkCode
# Date: 11/30/2026, 8:53:13 PM
# ======================================


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        group_prev = dummy

        while True:
            # Find the k-th node of this group; stop if fewer than k remain
            kth = group_prev
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_next = kth.next

            # Reverse the group: point each node back, ending at group_next
            prev, curr = group_next, group_prev.next
            while curr != group_next:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            # Reconnect the reversed group to the rest of the list
            old_first = group_prev.next   # was the first node, now the last in the group
            group_prev.next = kth         # kth is now the first node in the group
            group_prev = old_first        # move to the end of this group   