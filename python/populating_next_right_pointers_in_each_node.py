# ======================================
# LeetCode Problem: populating next right pointers in each node
# Language: python3
# Link: https://leetcode.com/problems/populating-next-right-pointers-in-each-node/
# Synced by: LinkCode
# Date: 12/3/2026, 9:33:27 AM
# ======================================


class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
            return None

        leftmost = root

        while leftmost.left:
            current = leftmost

            while current:
                current.left.next = current.right

                if current.next:
                    current.right.next = current.next.left

                current = current.next

            leftmost = leftmost.left

        return root