# ──────────────────────────────────────────────────
# Problem  : 23. Merge k Sorted Lists
# Difficulty: Hard
# Tags     : Linked List, Divide and Conquer, Heap (Priority Queue), Merge Sort, Tournament Sort
# Link     : https://leetcode.com/problems/merge-k-sorted-lists/
# Runtime  : 18 ms (beats 49%)
# Memory   : 17880000 (beats 83%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

import heapq

# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        heap = []

        # Push (node.val, unique_index, node) so equal node.val never compares ListNode objects
        for idx, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, idx, node))

        dummy = ListNode(0)
        curr = dummy

        while heap:
            val, idx, node = heapq.heappop(heap)
            curr.next = node
            curr = curr.next

            if node.next:
                heapq.heappush(heap, (node.next.val, idx, node.next))

        return dummy.next