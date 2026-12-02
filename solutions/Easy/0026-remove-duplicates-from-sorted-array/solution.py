# ──────────────────────────────────────────────────
# Problem  : 26. Remove Duplicates from Sorted Array
# Difficulty: Easy
# Tags     : Array, Two Pointers
# Link     : https://leetcode.com/problems/remove-duplicates-from-sorted-array/
# Runtime  : 2 ms (beats 80%)
# Memory   : 13632000 (beats 57%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0

        write = 1  # Position where the next unique element will be written

        for read in range(1, len(nums)):
            if nums[read] != nums[read - 1]:
                nums[write] = nums[read]
                write += 1

        return write