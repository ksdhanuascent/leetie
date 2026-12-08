# ──────────────────────────────────────────────────
# Problem  : 14. Longest Common Prefix
# Difficulty: Easy
# Tags     : Array, String, Trie
# Link     : https://leetcode.com/problems/longest-common-prefix/
# Runtime  : 1 ms (beats 52%)
# Memory   : 12256000 (beats 61%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""

        for i in range(len(strs[0])):
            char = strs[0][i]
            for s in strs[1:]:
                if i == len(s) or s[i] != char:
                    return strs[0][:i]

        return strs[0]