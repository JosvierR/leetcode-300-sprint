Each `_build/content/<category>.py` file must define:

```python
PROBLEMS = {
    1: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:\n    def twoSum(self, nums: List[int], target: int) -> List[int]:\n        ...""",
        "plain": "original summary",
        "pattern": "why this pattern",
        "brute": "brute force explanation",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "step by step interview solution",
        "why": "invariant / reasoning, not a line-by-line narration",
        "walkthrough": "one original example walked through",
        "complexity": ("O(n)", "O(n)"),
        "edges": ["edge case 1", "edge case 2"],
        "mistakes": ["mistake 1", "mistake 2"],
        "takeaway": "one lesson",
        "alternatives": "optional markdown, or omit",
    },
}
```

Rules:
- Independently written explanations. No LeetCode statement/editorial copy.
- Interview-quality Python 3. Match common LeetCode method names and signatures.
- Include typing imports when used.
- Include ListNode/TreeNode/Node helper classes in `helpers` when the signature needs them.
- No mutable default arguments.
- No golfed one-liners.
- Code must parse with ast.parse.
- Explanations must be specific to THIS problem's algorithm.
