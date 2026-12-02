# ======================================
# LeetCode Problem: convert sorted array to binary search tree
# Language: python3
# Link: https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/
# Synced by: LinkCode
# Date: 12/2/2026, 8:43:59 PM
# ======================================


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:

        def build(left, right):
            if left > right:
                return None

            mid = (left + right) // 2

            root = TreeNode(nums[mid])

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(nums) - 1)