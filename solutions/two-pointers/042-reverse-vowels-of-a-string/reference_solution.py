"""
Sprint Problem: 042
Problem: Reverse Vowels of a String
Pattern: Two Pointers
Difficulty: Easy
LeetCode: https://leetcode.com/problems/reverse-vowels-of-a-string/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            while left < right and chars[left] not in vowels:
                left += 1
            while left < right and chars[right] not in vowels:
                right -= 1
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1
        return "".join(chars)
