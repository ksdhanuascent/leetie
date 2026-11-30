# ──────────────────────────────────────────────────
# Problem  : 15. 3Sum
# Difficulty: Medium
# Tags     : Array, Two Pointers, Sorting
# Link     : https://leetcode.com/problems/3sum/
# Runtime  : 592 ms (beats 88%)
# Memory   : 18192000 (beats 66%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n - 2):
            # If the smallest possible sum from index i is > 0, no further triplets exist
            if nums[i] > 0:
                break

            # Skip duplicate anchor values to avoid duplicate triplets
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    res.append([nums[i], nums[left], nums[right]])

                    # Skip duplicate values on both pointers
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1

                    left += 1
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1

        return res