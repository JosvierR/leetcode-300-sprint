# 063. Evaluate Reverse Polish Notation

LeetCode: https://leetcode.com/problems/evaluate-reverse-polish-notation/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Evaluate an arithmetic expression written in reverse Polish notation: operators come after their two operands. Tokens are integers or one of +, -, *, /. Division truncates toward zero.

## Pattern Recognition

RPN is already in evaluation order. A stack holds values that are waiting for an operator. Each operator consumes the two most recent values.

## Brute Force Approach

Rewrite the token list into an infix tree and evaluate recursively. Correct, but you rebuild structure that RPN already encoded.

### Complexity

Time: O(n)

Space: O(n)

## Optimal Approach

Scan tokens. Push numbers. On an operator, pop the right operand, then the left, apply the operator, and push the result. The last remaining value is the answer. Use int(left / right) so Python truncates toward zero instead of flooring.

## Why It Works

In postfix, every operator applies to the two most recently completed sub-expressions, which sit at the top of the stack. Evaluation never needs lookahead. Operand order matters for - and /: the first pop is the right-hand side.

## Walkthrough

tokens = ['5', '3', '-', '2', '*']  meaning (5 - 3) * 2

- '5': push 5. stack = [5]
- '3': push 3. stack = [5, 3]
- '-': right=3, left=5, push 2. stack = [2]
- '2': push 2. stack = [2, 2]
- '*': right=2, left=2, push 4. stack = [4]

Answer 4. For division, ['7', '-3', '/'] yields int(7 / -3) = int(-2.333...) = -2, not Python's floor-div -3.

## Complexity

Time: O(n)

Space: O(n)

## Edge Cases

- A single number with no operators.
- Negative operands and division toward zero.
- Subtraction and division are not commutative; pop order is right then left.
- Deeply nested postfix that keeps many pending operands.

## Common Mistakes

- Using // which floors negatives instead of truncating toward zero.
- Popping left before right, which flips subtraction and division.
- Treating multi-digit strings as operators because they contain a minus sign; negatives arrive as number tokens like '-2'.

## Interview Takeaway

Postfix evaluation is a stack of numbers: operators always consume the last two results.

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
