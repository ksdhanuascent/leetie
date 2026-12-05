# ──────────────────────────────────────────────────
# Problem  : 31. Next Permutation
# Difficulty: Medium
# Tags     : Array, Two Pointers
# Link     : https://leetcode.com/problems/next-permutation/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12248000 (beats 37%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        pivot = n - 2

        # 1. Find the rightmost index where nums[pivot] < nums[pivot + 1]
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        # 2. If a pivot exists, find the rightmost element > nums[pivot] and swap
        if pivot >= 0:
            swap_idx = n - 1
            while nums[swap_idx] <= nums[pivot]:
                swap_idx -= 1
            nums[pivot], nums[swap_idx] = nums[swap_idx], nums[pivot]

        # 3. Reverse the suffix from pivot + 1 to the end to get the smallest order
        left, right = pivot + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1