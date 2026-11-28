# ──────────────────────────────────────────────────
# Problem  : 24. Swap Nodes in Pairs
# Difficulty: Medium
# Tags     : Linked List, Recursion
# Link     : https://leetcode.com/problems/swap-nodes-in-pairs/
# Runtime  : 0 ms (beats 100%)
# Memory   : 12104000 (beats 90%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────


class Solution(object):
    def swapPairs(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            first = prev.next
            second = first.next

            # Rewire links without touching node values
            prev.next = second
            first.next = second.next
            second.next = first

            # Move prev two steps ahead (to the swapped first node)
            prev = first

        return dummy.next