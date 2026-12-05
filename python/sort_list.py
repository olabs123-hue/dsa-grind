# ======================================
# LeetCode Problem: sort list
# Language: python3
# Link: https://leetcode.com/problems/sort-list/
# Synced by: LinkCode
# Date: 12/5/2026, 11:34:56 PM
# ======================================


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head or not head.next:
            return head

        n = 0
        current = head

        while current:
            n += 1
            current = current.next

        def split(node, size):
            if not node:
                return None

            for _ in range(size - 1):
                if not node.next:
                    break
                node = node.next

            second = node.next
            node.next = None
            return second

        def merge(left, right, tail):
            while left and right:
                if left.val <= right.val:
                    tail.next = left
                    left = left.next
                else:
                    tail.next = right
                    right = right.next

                tail = tail.next

            tail.next = left if left else right

            while tail.next:
                tail = tail.next

            return tail

        dummy = ListNode(0)
        dummy.next = head
        size = 1

        while size < n:
            current = dummy.next
            tail = dummy

            while current:
                left = current
                right = split(left, size)
                current = split(right, size)

                tail = merge(left, right, tail)

            size *= 2

        return dummy.next