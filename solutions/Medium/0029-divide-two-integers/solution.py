# ──────────────────────────────────────────────────
# Problem  : 29. Divide Two Integers
# Difficulty: Medium
# Tags     : Math, Bit Manipulation
# Link     : https://leetcode.com/problems/divide-two-integers/
# Runtime  : 3 ms (beats 18%)
# Memory   : 12116000 (beats 66%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        # Overflow case: -2^31 / -1 = 2^31, which exceeds 32-bit signed max
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Result is negative if signs of dividend and divisor differ
        negative = (dividend < 0) ^ (divisor < 0)

        # Convert to positive magnitudes for bit-shift subtraction
        a = abs(dividend)
        b = abs(divisor)
        quotient = 0

        while a >= b:
            temp = b
            multiple = 1

            # Find largest 2^k * b that can still be subtracted from a
            while a >= (temp << 1):
                temp <<= 1
                multiple <<= 1

            a -= temp
            quotient += multiple

        if negative:
            quotient = -quotient

        # Clamp within signed 32-bit range
        return max(INT_MIN, min(INT_MAX, quotient))