# ======================================
# LeetCode Problem: populating next right pointers in each node ii
# Language: python3
# Link: https://leetcode.com/problems/populating-next-right-pointers-in-each-node-ii/
# Synced by: LinkCode
# Date: 12/3/2026, 9:38:26 AM
# ======================================


class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        current = root

        while current:
            dummy = Node(0)
            tail = dummy

            while current:
                if current.left:
                    tail.next = current.left
                    tail = tail.next

                if current.right:
                    tail.next = current.right
                    tail = tail.next

                current = current.next

            current = dummy.next

        return root