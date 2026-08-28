# 071. Basic Calculator

LeetCode: https://leetcode.com/problems/basic-calculator/

Difficulty: Hard

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Evaluate an expression with non-negative integers, '+', '-', parentheses, and spaces. There is no '*', '/', or unary plus as a separate token, but a minus before a group such as '-(1+2)' is in scope. Parentheses can nest.

## Pattern Recognition

A running result and a sign describe the current (innermost) scope. The stack stores the frozen result and sign of the outer scope when a '(' opens a new one. Only + and - exist, so every number is added as sign * number.

## Brute Force Approach

Recursively find matching parentheses, evaluate the inside, replace the group with that value, and repeat. Correct but heavier to implement under interview time.

### Complexity

Time: O(n^2)

Space: O(n)

## Optimal Approach

Maintain result (sum so far in this scope), sign (+1 or -1 for the next number), and num (the number currently being parsed).

- Digit: num = num * 10 + digit.
- '+' / '-': commit sign * num into result, reset num, set sign to +1 or -1.
- '(': the current scope is interrupted. Push result, then push sign. Reset result=0, sign=1, num=0 so the inside starts a fresh sum.
- ')': commit the last number inside, then pop the outer sign and multiply (this applies the minus in '-(...)'), then pop the outer result and add.
- Spaces: ignore.
- After the loop: commit the trailing number.

The stack always holds pairs (outer_result, outer_sign) from not-yet-closed '('.

## Why It Works

Addition is associative once every term is reduced to a signed integer. Parentheses only change which terms are grouped before an outer sign applies. Pushing (result, sign) on '(' is a scope switch: the inner expression evaluates independently, then the saved sign scales it, and the saved result resumes. Unary-looking minus is just an operator with num=0: seeing '-' commits 0 and sets sign=-1, so the next number or group is subtracted.

## Walkthrough

s = '8-(3-2)+1'

char  result  sign  num  stack         notes
8     0       1     8    []
-     8       -1    0    []            commit +8
(     0       1     0    [8, -1]       freeze outer 8 with sign -1
3     0       1     3    [8, -1]
-     3       -1    0    [8, -1]       commit +3 inside
2     3       -1    2    [8, -1]
)     1 then 7  (sign leftover unused because num=0)
      Inside: result=3+(-1)*2=1.
      * popped sign -1 -> -1, + popped 8 -> 7.
+     7       1     0    []            commit leftover num 0, sign becomes +
1     7       1     1    []
end   8                                commit +1

8 - (3 - 2) + 1 = 8. Nested signs work because the inner '-' only affects the inner result; the outer '-' scales the whole inner result.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Recursive descent: parse an expression as signed terms, and a term is a number or '(' expression ')'. Same linear scan with the call stack instead of an explicit one.

## Edge Cases

- Spaces anywhere between tokens.
- Multi-digit numbers.
- Leading minus on a group: '-(2+3)'.
- Nested parentheses: '((1))'.
- Expression that is a single number.
- Empty groups are not given; still reset num on '(' so stale digits cannot leak.

## Common Mistakes

- Pushing only the result and forgetting the sign, so '-(1+2)' becomes +3.
- Popping in the wrong order: you must pop sign first if you pushed result then sign.
- Forgetting to add sign * num after the loop, dropping the last number.
- Resetting sign incorrectly inside parentheses so inner '+' is ignored.
- Building numbers without * 10, so 12 is treated as 1 then 2.
- Trying to handle '*' here; this problem is + - and parens only.

## Interview Takeaway

On '(' push (result, sign) and start a new sum at 0; on ')' fold sign*inner back into the saved outer result.

## Reference Solution

See `reference_solution.py`.

## My Solution

See `my_solution.py`.

## Personal Review

[ ] Attempted on LeetCode

[ ] Solved without help

[ ] Needed a hint

[ ] Reviewed reference solution

[ ] Re solved independently

[ ] Interview ready
