# ──────────────────────────────────────────────────
# Problem  : 12. Integer to Roman
# Difficulty: Medium
# Tags     : Hash Table, Math, String
# Link     : https://leetcode.com/problems/integer-to-roman/
# Runtime  : 13 ms (beats 22%)
# Memory   : 12264000 (beats 46%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def intToRoman(self, num):
        """
        :type num: int
        :rtype: str
        """
        val_map = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]

        res = []
        for val, symbol in val_map:
            if num == 0:
                break
            count, num = divmod(num, val)
            if count:
                res.append(symbol * count)

        return "".join(res)