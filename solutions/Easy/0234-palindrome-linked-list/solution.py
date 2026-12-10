# ──────────────────────────────────────────────────
# Problem  : 234. Palindrome Linked List
# Difficulty: Easy
# Tags     : Linked List, Two Pointers, Stack, Recursion
# Link     : https://leetcode.com/problems/palindrome-linked-list/
# Runtime  : 170 ms (beats 12%)
# Memory   : 84368000 (beats 17%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

class Solution(object):
    def isPalindrome(self, head):
        
        vals = []
        curr = head
        while curr:
            vals.append(curr.val)
            curr = curr.next

        return vals == vals[::-1]