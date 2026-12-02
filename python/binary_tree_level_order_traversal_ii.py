# ======================================
# LeetCode Problem: binary tree level order traversal ii
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-level-order-traversal-ii/
# Synced by: LinkCode
# Date: 12/2/2026, 8:00:34 PM
# ======================================


from collections import deque

class Solution:
    def levelOrderBottom(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level = []

            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result[::-1]