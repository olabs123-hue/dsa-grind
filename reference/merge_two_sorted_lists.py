# ======================================
# LeetCode Problem: merge two sorted lists
# Language: python3
# Link: https://leetcode.com/problems/merge-two-sorted-lists/
# Synced by: LinkCode
# Date: 11/30/2026, 8:51:00 PM
# ======================================


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next

        # At most one list still has nodes; attach the rest
        tail.next = list1 or list2

        return dummy.next