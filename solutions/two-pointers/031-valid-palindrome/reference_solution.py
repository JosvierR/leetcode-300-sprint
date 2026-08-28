"""
Sprint Problem: 031
Problem: Valid Palindrome
Pattern: Two Pointers
Difficulty: Easy
LeetCode: https://leetcode.com/problems/valid-palindrome/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].casefold() != s[right].casefold():
                return False
            left += 1
            right -= 1
        return True
