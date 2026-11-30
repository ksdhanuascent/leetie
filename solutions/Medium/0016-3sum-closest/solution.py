# ──────────────────────────────────────────────────
# Problem  : 16. 3Sum Closest
# Difficulty: Medium
# Tags     : Array, Two Pointers, Sorting
# Link     : https://leetcode.com/problems/3sum-closest/
# Runtime  : 471 ms (beats 43%)
# Memory   : 12056000 (beats 87%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def threeSumClosest(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        nums.sort()
        n = len(nums)
        closest = nums[0] + nums[1] + nums[2]

        for i in range(n - 2):
            # Optional duplicate anchor skip for slightly faster inner scans
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, n - 1
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]

                if current_sum == target:
                    return target

                if abs(current_sum - target) < abs(closest - target):
                    closest = current_sum

                if current_sum < target:
                    left += 1
                else:
                    right -= 1

        return closest