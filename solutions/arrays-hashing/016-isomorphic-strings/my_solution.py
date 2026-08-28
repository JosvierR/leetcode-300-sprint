"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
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
