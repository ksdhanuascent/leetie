# ──────────────────────────────────────────────────
# Problem  : 30. Substring with Concatenation of All Words
# Difficulty: Hard
# Tags     : Hash Table, String, Sliding Window
# Link     : https://leetcode.com/problems/substring-with-concatenation-of-all-words/
# Runtime  : 33 ms (beats 63%)
# Memory   : 12908000 (beats 77%)
# Language : python
# Copyright: (c) 2026 ksdhanuascent. All rights reserved.
# Synced by: leetie
# ──────────────────────────────────────────────────

from collections import Counter

class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []

        word_len = len(words[0])
        num_words = len(words)
        total_len = word_len * num_words
        n = len(s)

        if n < total_len:
            return []

        target = Counter(words)
        res = []

        # Offset starting position by 0 .. word_len - 1 so we align on word boundaries
        for offset in range(word_len):
            left = offset
            right = offset
            window = Counter()
            matched = 0

            while right + word_len <= n:
                word = s[right:right + word_len]
                right += word_len

                if word in target:
                    window[word] += 1
                    matched += 1

                    # Shrink from the left if a word appears more times than allowed
                    while window[word] > target[word]:
                        left_word = s[left:left + word_len]
                        left += word_len
                        window[left_word] -= 1
                        matched -= 1

                    # Record index when all words match exact frequencies
                    if matched == num_words:
                        res.append(left)

                        # Slide left by one word to continue searching
                        left_word = s[left:left + word_len]
                        left += word_len
                        window[left_word] -= 1
                        matched -= 1
                else:
                    # Invalid word breaks contiguous concatenation; reset window
                    window.clear()
                    matched = 0
                    left = right

        return res