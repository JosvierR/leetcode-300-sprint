"""
answerscode study copy.

Auto-filled from reference_solution.py so the viewer can show a working solution.
This is not an independently written personal solution.
Replace this with your own LeetCode Accepted code after you solve the problem independently.

Status: REVIEW
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        parts = []
        for token in path.split("/"):
            if token == "" or token == ".":
                continue
            if token == "..":
                if parts:
                    parts.pop()
            else:
                parts.append(token)
        return "/" + "/".join(parts)
