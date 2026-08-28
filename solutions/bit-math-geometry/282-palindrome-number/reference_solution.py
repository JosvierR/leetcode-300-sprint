"""
Sprint Problem: 282
Problem: Palindrome Number
Pattern: Bit Manipulation / Math / Geometry
Difficulty: Easy
LeetCode: https://leetcode.com/problems/palindrome-number/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10
        return x == reversed_half or x == reversed_half // 10
