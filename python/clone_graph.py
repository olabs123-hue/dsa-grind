# ======================================
# LeetCode Problem: clone graph
# Language: python3
# Link: https://leetcode.com/problems/clone-graph/
# Synced by: LinkCode
# Date: 12/4/2026, 2:04:53 PM
# ======================================


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        visited = {}

        def dfs(current):
            if current in visited:
                return visited[current]

            clone = Node(current.val)
            visited[current] = clone

            for neighbor in current.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)