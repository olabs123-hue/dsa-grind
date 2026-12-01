# ======================================
# LeetCode Problem: remove duplicates from sorted list ii
# Language: python3
# Link: https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/
# Synced by: LinkCode
# Date: 12/1/2026, 11:38:28 AM
# ======================================


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prev = dummy       # the last node known to be kept
        curr = head

        while curr:
            if curr.next and curr.val == curr.next.val:
                dup_val = curr.val
                # Skip every node that has this value
                while curr and curr.val == dup_val:
                    curr = curr.next
                prev.next = curr   # unlink the whole run of duplicates
            else:
                prev = curr        # curr is unique, so keep it
                curr = curr.next

        return dummy.next