# ======================================
# LeetCode Problem: house robber iii
# Language: python3
# Link: https://leetcode.com/problems/house-robber-iii/
# Synced by: LinkCode
# Date: 1/2/2027, 6:02:56 AM
# ======================================


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:

        def dfs(node):
            if not node:
                return (0, 0)

            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)

            rob = node.val + left_skip + right_skip

            skip = max(left_rob, left_skip) + \
                   max(right_rob, right_skip)

            return (rob, skip)

        return max(dfs(root))