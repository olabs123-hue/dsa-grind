# ======================================
# LeetCode Problem: design underground system
# Language: python3
# Link: https://leetcode.com/problems/design-underground-system/
# Synced by: LinkCode
# Date: 12/9/2026, 12:34:06 AM
# ======================================


class UndergroundSystem:

    def __init__(self):
        self.check_ins = {}
        self.routes = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_ins[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start_station, start_time = self.check_ins.pop(id)

        route = (start_station, stationName)
        duration = t - start_time

        total_time, count = self.routes.get(route, (0, 0))

        self.routes[route] = (total_time + duration, count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total_time, count = self.routes[(startStation, endStation)]

        return total_time / count