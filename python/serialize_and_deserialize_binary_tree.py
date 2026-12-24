# ======================================
# LeetCode Problem: serialize and deserialize binary tree
# Language: python3
# Link: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
# Synced by: LinkCode
# Date: 12/24/2026, 11:06:07 AM
# ======================================


class Codec:

    def serialize(self, root):
        result = []

        def dfs(node):
            if not node:
                result.append("null")
                return

            result.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(result)

    def deserialize(self, data):
        values = iter(data.split(","))

        def dfs():
            val = next(values)

            if val == "null":
                return None

            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()