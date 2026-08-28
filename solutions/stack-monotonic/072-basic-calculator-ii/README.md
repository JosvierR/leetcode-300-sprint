# 072. Basic Calculator II

LeetCode: https://leetcode.com/problems/basic-calculator-ii/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Evaluate an expression with non-negative integers, '+', '-', '*', '/', and spaces. No parentheses. '*' and '/' bind tighter than '+' and '-'. Division truncates toward zero.

## Pattern Recognition

A stack of terms that are already signed. High-precedence * and / collapse immediately with the previous term. Low-precedence + and - only choose the sign of the next term, which is pushed and summed at the end.

## Brute Force Approach

Tokenize, then run two passes: first all * and /, then + and -. Extra lists, same idea.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Track the last operator `op` (start as '+') and the number just finished. Whenever you hit a new operator (or the end of the string), apply `op` to `num`:
- '+': push num
- '-': push -num
- '*': push pop() * num
- '/': push int(pop() / num) to truncate toward zero

Then set op to the operator you just saw and reset num. Spaces are skipped for parsing but the end-of-string check still flushes the last number. The answer is the sum of the stack.

## Why It Works

After expanding '-', every expression is a sum of terms, and a term is a product/quotient chain. Applying * and / immediately reduces a term to one integer. '+' and '-' only start a new term (positive or negative). No parentheses means you never need a second scope.

## Walkthrough

s = '3+2*2-8/3'

op starts as '+'.
- finish 3 with op '+': push 3. stack=[3]. op='+'
- finish 2 with op '+': push 2. stack=[3,2]. op='*'
- finish 2 with op '*': pop 2, push 4. stack=[3,4]. op='-'
- finish 8 with op '-': push -8. stack=[3,4,-8]. op='/'
- finish 3 with op '/': pop -8, int(-8/3)=int(-2.666)=-2. stack=[3,4,-2]

sum = 5. Check: 3 + 4 - 2 = 5, and 8/3 truncates to 2.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- Spaces around operators.
- Division truncating toward zero, including negative terms from a prior minus.
- A trailing number with no operator after it.
- Single number.
- Mix of * and / in a chain: they apply left to right because each collapses immediately.

## Common Mistakes

- Using //, which floors negatives (int(-3/2) is -1; -3//2 is -2).
- Applying + as eagerly as *, which breaks precedence.
- Not flushing the last number when the string ends on a digit.
- Forgetting that '-' pushes a negative term rather than subtracting later from a running total incorrectly with * mixed in.

## Interview Takeaway

Push signed terms for + and -; collapse the top term immediately for * and /; sum the stack.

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
