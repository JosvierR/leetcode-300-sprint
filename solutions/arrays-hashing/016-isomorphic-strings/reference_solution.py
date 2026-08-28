"""
Sprint Problem: 016
Problem: Isomorphic Strings
Pattern: Arrays & Hashing
Difficulty: Easy
LeetCode: https://leetcode.com/problems/isomorphic-strings/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_to_t: dict[str, str] = {}
        t_to_s: dict[str, str] = {}
        for source, target in zip(s, t):
            mapped = s_to_t.get(source)
            if mapped is not None and mapped != target:
                return False
            reverse = t_to_s.get(target)
            if reverse is not None and reverse != source:
                return False
            s_to_t[source] = target
            t_to_s[target] = source
        return True
