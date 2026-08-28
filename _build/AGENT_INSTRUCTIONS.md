# Content agent instructions

Write one Python module that defines `PROBLEMS` for your assigned sprint numbers.

Output file: `_build/content/<name>.py`

Do not write files under `solutions/`. The generator does that later.

## Schema

Every sprint number maps to a dict with:

- `imports`: string, e.g. `from typing import List, Optional`
- `helpers`: string with helper classes, or `""`
- `code`: complete implementation, typically `class Solution` or the design class LeetCode asks for
- `plain`, `pattern`, `brute`, `optimal`, `why`, `walkthrough`, `takeaway`: original prose
- `brute_complexity`: tuple `(time, space)` like `("O(n^2)", "O(1)")`
- `complexity`: tuple for the implemented approach
- `edges`: list of strings
- `mistakes`: list of strings
- `alternatives`: optional markdown string

## Quality

- Original explanations. Never copy LeetCode statements, examples, or editorials.
- Teach the actual algorithm: state, transition, invariant, window rule, stack rule, etc.
- Walkthrough must use a small original example and show the evolving state.
- Interview-quality Python 3. Readable names. Type hints. No golf.
- Match common LeetCode method names (`twoSum`, `isAnagram`, `LRUCache`, ...).
- No mutable default arguments. Use `neighbors is None`.
- Code must `ast.parse`.
- Do not populate `my_solution.py`.
- Do not claim the user wrote the reference.

## Helpers

ListNode:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

TreeNode:

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

Random pointer Node, graph Node, and next-pointer Node as required by the signature.

For Guess Number, call `guess(mid)` inside the method; do not define a fake production API.

## File shape

```python
"""Content for sprints XXX-YYY."""

PROBLEMS = {
    12: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xor = 0
        for value in nums:
            xor ^= value
        return xor
""",
        "plain": "...",
        "pattern": "...",
        "brute": "...",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "...",
        "why": "...",
        "walkthrough": "...",
        "complexity": ("O(n)", "O(1)"),
        "edges": ["..."],
        "mistakes": ["..."],
        "takeaway": "...",
    },
}
```

Keep `code` as a triple-quoted string with real newlines. After writing, run a Python snippet that imports the module and checks every required key exists for each assigned sprint.
