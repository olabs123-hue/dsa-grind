# ======================================
# LeetCode Problem: insert delete getrandom o1
# Language: python3
# Link: https://leetcode.com/problems/insert-delete-getrandom-o1/
# Synced by: LinkCode
# Date: 12/7/2026, 8:01:31 AM
# ======================================


import random

class RandomizedSet:

    def __init__(self):
        self.nums = []
        self.indices = {}

    def insert(self, val: int) -> bool:
        if val in self.indices:
            return False

        self.indices[val] = len(self.nums)
        self.nums.append(val)

        return True

    def remove(self, val: int) -> bool:
        if val not in self.indices:
            return False

        index = self.indices[val]
        last = self.nums[-1]

        self.nums[index] = last
        self.indices[last] = index

        self.nums.pop()
        del self.indices[val]

        return True

    def getRandom(self) -> int:
        return random.choice(self.nums)