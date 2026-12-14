# ======================================
# LeetCode Problem: binary tree right side view
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-right-side-view/
# Synced by: LinkCode
# Date: 12/14/2026, 9:53:14 PM
# ======================================


from typing import List, Optional
from collections import deque

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_size = len(queue)

            for i in range(level_size):
                node = queue.popleft()

                if i == level_size - 1:
                    result.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

        return result