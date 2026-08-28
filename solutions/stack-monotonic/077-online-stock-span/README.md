# 077. Online Stock Span

LeetCode: https://leetcode.com/problems/online-stock-span/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

A stream of daily prices arrives one at a time. The span of today is how many consecutive days ending today all have price <= today's price. Return that span for each new price, including today.

## Pattern Recognition

Online next-greater to the left, implemented as a monotonic decreasing stack of (price, span). Popping a cheaper-or-equal day absorbs its already-computed span so we do not walk those days again.

## Brute Force Approach

Store every price and, on each next, walk backward until a higher price. Amortized still bad if prices climb.

### Complexity

Time: O(n) per query worst

Space: O(n)

## Optimal Approach

Stack holds strictly decreasing prices (bottom is the most recent previous price that is still above later ones). On a new price, pop every top with price <= today, adding those tops' spans into today's span (start from 1 for today). Then push (today_price, today_span). The new top below, if any, is the first previous day that is strictly more expensive, which is where the consecutive run must stop.

## Why It Works

If a previous day is <= today, it belongs in today's span, and so does everything that day already spanned, because those days were <= that day hence <= today. A pop discovers a consecutive block of days that can be folded into the new span in O(1). Each day is pushed once and popped once across the whole stream.

## Walkthrough

prices: 40, then 30, then 35, then 50

40: stack empty, span=1. stack=[(40,1)]
30: 40 <= 30? no. span=1. stack=[(40,1),(30,1)]
35: 30 <= 35, pop, span=1+1=2. 40 <= 35? no. push (35,2).
    35's span covers itself and the 30 day.
50: 35 <= 50, pop, span=1+2=3; 40 <= 50, pop, span=3+1=4.
    span=4, the whole history.

Without stored spans we would rescan 30 and 40 separately; the pop adds them in chunks.

## Complexity

Time: O(1) amortized per next

Space: O(n)

## Edge Cases

- First price always spans 1.
- Strictly decreasing stream: every span is 1.
- Equal prices: span includes the ties because of <=.
- A new record high spans the entire history.

## Common Mistakes

- Using < instead of <=, which excludes equal-price days from the span.
- Storing only prices and not spans, then still needing to count popped days one by one (works but slower to write and easy to off-by-one).
- Resetting the stack instead of keeping previous higher prices.

## Interview Takeaway

A decreasing stack of (price, span) lets today's span swallow every consecutive cheaper-or-equal block in amortized O(1).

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
