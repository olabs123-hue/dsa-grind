# ======================================
# LeetCode Problem: binary search tree iterator
# Language: python3
# Link: https://leetcode.com/problems/binary-search-tree-iterator/
# Synced by: LinkCode
# Date: 12/11/2026, 5:55:25 PM
# ======================================


class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        self._pushLeft(root)

    def _pushLeft(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        node = self.stack.pop()
        self._pushLeft(node.right)

        return node.val

    def hasNext(self) -> bool:
        return len(self.stack) > 0