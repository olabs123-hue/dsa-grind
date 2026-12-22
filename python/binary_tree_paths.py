# ======================================
# LeetCode Problem: binary tree paths
# Language: python3
# Link: https://leetcode.com/problems/binary-tree-paths/
# Synced by: LinkCode
# Date: 12/22/2026, 9:59:27 AM
# ======================================


class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        result = []

        def dfs(node, path):
            if not node:
                return

            path.append(str(node.val))

            if not node.left and not node.right:
                result.append("->".join(path))
            else:
                dfs(node.left, path)
                dfs(node.right, path)

            path.pop()

        dfs(root, [])
        return result