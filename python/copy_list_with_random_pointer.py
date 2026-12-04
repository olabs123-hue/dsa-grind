# ======================================
# LeetCode Problem: copy list with random pointer
# Language: python3
# Link: https://leetcode.com/problems/copy-list-with-random-pointer/
# Synced by: LinkCode
# Date: 12/4/2026, 3:08:50 PM
# ======================================


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Step 1: Insert cloned nodes
        current = head

        while current:
            clone = Node(current.val)
            clone.next = current.next
            current.next = clone
            current = clone.next

        # Step 2: Assign random pointers
        current = head

        while current:
            if current.random:
                current.next.random = current.random.next

            current = current.next.next

        # Step 3: Separate the two lists
        current = head
        new_head = head.next

        while current:
            clone = current.next
            current.next = clone.next

            if clone.next:
                clone.next = clone.next.next

            current = current.next

        return new_head