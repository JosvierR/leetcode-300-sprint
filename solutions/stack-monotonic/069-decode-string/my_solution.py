"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def decodeString(self, s: str) -> str:
        count_stack = []
        string_stack = []
        current = []
        k = 0
        for char in s:
            if char.isdigit():
                k = k * 10 + int(char)
            elif char == "[":
                count_stack.append(k)
                string_stack.append("".join(current))
                current = []
                k = 0
            elif char == "]":
                decoded = "".join(current) * count_stack.pop()
                current = list(string_stack.pop() + decoded)
            else:
                current.append(char)
        return "".join(current)
