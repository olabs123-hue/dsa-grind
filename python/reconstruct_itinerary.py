# ======================================
# LeetCode Problem: reconstruct itinerary
# Language: python3
# Link: https://leetcode.com/problems/reconstruct-itinerary/
# Synced by: LinkCode
# Date: 12/31/2026, 5:39:04 PM
# ======================================


from collections import defaultdict

class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)

        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)

        route = []

        def dfs(airport):
            while graph[airport]:
                dfs(graph[airport].pop())

            route.append(airport)

        dfs("JFK")

        return route[::-1]