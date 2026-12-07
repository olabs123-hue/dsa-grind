# ======================================
# LeetCode Problem: flatten a multilevel doubly linked list
# Language: python3
# Link: https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/
# Synced by: LinkCode
# Date: 12/7/2026, 10:31:49 AM
# ======================================


class Solution:
    def flatten(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head

        stack = [head]
        prev = None

        while stack:
            current = stack.pop()

            if prev:
                prev.next = current
                current.prev = prev

            if current.next:
                stack.append(current.next)

            if current.child:
                stack.append(current.child)
                current.child = None

            prev = current

        return head