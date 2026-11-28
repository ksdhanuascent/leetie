# ──────────────────────────────────────────────────
# Problem  : 22. Generate Parentheses
# Difficulty: Medium
# Tags     : String, Dynamic Programming, Backtracking, Bracket Sequences
# Link     : https://leetcode.com/problems/generate-parentheses/
# Runtime  : 2 ms (beats 43%)
# Memory   : 12560000 (beats 64%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        result = []
        path = []

        def backtrack(open_count, close_count):
            if len(path) == 2 * n:
                result.append("".join(path))
                return

            if open_count < n:
                path.append("(")
                backtrack(open_count + 1, close_count)
                path.pop()

            if close_count < open_count:
                path.append(")")
                backtrack(open_count, close_count + 1)
                path.pop()

        backtrack(0, 0)
        return result