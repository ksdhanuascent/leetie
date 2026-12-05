# ──────────────────────────────────────────────────
# Problem  : 32. Longest Valid Parentheses
# Difficulty: Hard
# Tags     : String, Dynamic Programming, Stack, Bracket Sequences
# Link     : https://leetcode.com/problems/longest-valid-parentheses/
# Runtime  : 17 ms (beats 96%)
# Memory   : 13184000 (beats 89%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def longestValidParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack = [-1]
        max_len = 0

        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    # Unmatched ')' becomes the new base index
                    stack.append(i)
                else:
                    # Distance from current index to top of stack gives valid length
                    max_len = max(max_len, i - stack[-1])

        return max_len