# ======================================
# LeetCode Problem: binary tree zigzag level order traversal
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/
# Synced by: LinkCode
# Date: 12/2/2026, 3:52:29 PM
# ======================================


from collections import deque

class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        result = []
        queue = deque([root])
        left_to_right = True

        while queue:
            level = deque()

            for _ in range(len(queue)):
                node = queue.popleft()

                if left_to_right:
                    level.append(node.val)
                else:
                    level.appendleft(node.val)

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            result.append(list(level))
            left_to_right = not left_to_right

        return result