# 153. Find Median from Data Stream

LeetCode: https://leetcode.com/problems/find-median-from-data-stream/

Difficulty: Hard

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Stream integers one at a time and, after any prefix, return the median of everything seen so far. For an odd count the median is the middle value; for an even count it is the average of the two central values. Queries interleave with insertions, so you cannot afford to sort from scratch each time.

## Pattern Recognition

Two heaps split the stream into a lower half and an upper half. lo is a max-heap (values negated) of the smaller numbers; hi is a min-heap of the larger numbers. The median is either lo's max, or the average of lo's max and hi's min. Rebalance so lo has the same size as hi, or one extra.

## Brute Force Approach

Keep an array, append, sort, and read the middle. Each findMedian is O(n log n), which dies on a long stream.

### Complexity

Time: O(n log n) per query

Space: O(n)

## Optimal Approach

On addNum: push onto lo (as -num), then move lo's current max into hi. If hi now has more elements than lo, move hi's min back onto lo. That leaves lo.size == hi.size or lo.size == hi.size + 1. findMedian: if lo is larger, return -lo[0]; otherwise return the average of -lo[0] and hi[0]. Always use 2.0 so the even case is a float.

## Why It Works

Every new value is first forced through lo then into hi, which guarantees it lands in the correct half relative to the previous split: anything that belonged in the lower half will be popped back. Size rebalancing restores the invariant that lo holds the lower half (possibly one extra). Under that invariant the two roots are exactly the one or two middle values of the sorted stream, so the median is a peek, not a scan.

## Walkthrough

add 1: push lo, move to hi, hi is bigger so move back. lo=[-1], hi=[]. Median 1.
add 5: push -5 onto lo, move 5 into hi. lo=[-1], hi=[5]. Even: (1+5)/2 = 3.0.
add 2: push -2 onto lo, move 2 into hi which becomes [2, 5]; hi is bigger, move 2 back. lo=[-2, -1], hi=[5]. Odd: median 2.
add 6: push -6 onto lo, move 6 into hi. lo=[-2, -1], hi=[5, 6]. Even: (2+5)/2 = 3.5.
The lower heap always holds the small half; the upper heap the large half; the roots sit on the cut.

## Complexity

Time: O(log n) add, O(1) find

Space: O(n)

## Alternative Approaches

An insertion-sorted list (bisect) is O(n) per add and O(1) find — simpler, slower on large streams. An indexable Fenwick/segment tree on compressed values also works but is overkill in an interview.

## Edge Cases

- A single element: lo has size 1, hi is empty, median is that element.
- Even count: must average two ints; integer division would truncate.
- All values equal: both heaps fill with the same number; median is that number.
- Strictly decreasing stream: every insert still migrates through both heaps and rebalances.
- Negatives: negation for the max-heap is not the same as the value's sign; -(-3) must recover 3.

## Common Mistakes

- Forgetting to negate twice (store -num, read -lo[0]); a min-heap used as a max-heap without negation is wrong.
- Allowing |len(lo)-len(hi)| to exceed 1, so the roots are no longer the middle.
- Pushing only onto one heap and never migrating, so a large value stuck in lo corrupts the max.
- Returning an int for the even case, or averaging with // .
- Comparing heap tops without accounting for lo being negated.

## Interview Takeaway

Stream median is a max-heap of the low half plus a min-heap of the high half; rebalance sizes so the roots are the middle.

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
