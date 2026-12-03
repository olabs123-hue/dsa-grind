# ======================================
# LeetCode Problem: path sum ii
# Language: python3
# Link: https://leetcode.com/problems/path-sum-ii/
# Synced by: LinkCode
# Date: 12/3/2026, 9:07:24 AM
# ======================================


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        result = []

        def dfs(node, remaining, path):
            if not node:
                return

            path.append(node.val)
            remaining -= node.val

            if not node.left and not node.right:
                if remaining == 0:
                    result.append(path[:])
            else:
                dfs(node.left, remaining, path)
                dfs(node.right, remaining, path)

            path.pop()

        dfs(root, targetSum, [])
        return result