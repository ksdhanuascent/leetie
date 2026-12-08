# ──────────────────────────────────────────────────
# Problem  : 13. Roman to Integer
# Difficulty: Easy
# Tags     : Hash Table, Math, String
# Link     : https://leetcode.com/problems/roman-to-integer/
# Runtime  : 12 ms (beats 57%)
# Memory   : 11992000 (beats 94%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        roman_map = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        total = 0
        prev_value = 0

        for char in reversed(s):
            curr_value = roman_map[char]
            if curr_value < prev_value:
                total -= curr_value
            else:
                total += curr_value
            prev_value = curr_value

        return total