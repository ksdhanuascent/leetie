# ──────────────────────────────────────────────────
# Problem  : 231. Power of Two
# Difficulty: Easy
# Tags     : Math, Bit Manipulation, Recursion
# Link     : https://leetcode.com/problems/power-of-two/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12172000 (beats 50%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def isPowerOfTwo(self, n):
        return n > 0 and (n & (n - 1)) == 0