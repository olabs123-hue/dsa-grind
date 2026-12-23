# ======================================
# LeetCode Problem: expression add operators
# Language: python3
# Link: https://leetcode.com/problems/expression-add-operators/
# Synced by: LinkCode
# Date: 12/23/2026, 10:22:42 AM
# ======================================


class Solution:
    def addOperators(self, num: str, target: int) -> List[str]:
        result = []

        def dfs(index, path, total, prev):
            if index == len(num):
                if total == target:
                    result.append(path)
                return

            for i in range(index, len(num)):
                if i > index and num[index] == '0':
                    break

                part = num[index:i + 1]
                curr = int(part)

                if index == 0:
                    dfs(i + 1, part, curr, curr)
                else:
                    dfs(i + 1, path + "+" + part,
                        total + curr, curr)

                    dfs(i + 1, path + "-" + part,
                        total - curr, -curr)

                    dfs(i + 1, path + "*" + part,
                        total - prev + prev * curr,
                        prev * curr)

        dfs(0, "", 0, 0)
        return result