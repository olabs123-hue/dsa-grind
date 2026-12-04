# ======================================
# LeetCode Problem: gas station
# Language: python3
# Link: https://leetcode.com/problems/gas-station/
# Synced by: LinkCode
# Date: 12/4/2026, 2:14:19 PM
# ======================================


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):
            difference = gas[i] - cost[i]

            total += difference
            tank += difference

            if tank < 0:
                start = i + 1
                tank = 0

        return start if total >= 0 else -1