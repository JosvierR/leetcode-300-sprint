# 067. Largest Rectangle in Histogram

LeetCode: https://leetcode.com/problems/largest-rectangle-in-histogram/

Difficulty: Hard

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Bars stand side by side with given heights and width 1. A rectangle uses a contiguous run of bars and cannot be taller than the shortest bar in that run. Return the maximum area of any such rectangle.

## Pattern Recognition

Monotonic increasing stack of indices. For each bar we need the first strictly shorter bar on the left and on the right; those bounds are the largest width where this bar can be the limiting height. A pop discovers those two bounds at once.

## Brute Force Approach

For every pair of endpoints L, R, take min(heights[L..R]) * (R - L + 1). O(n^2) if you maintain the running min as R grows from each L.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Keep a stack of indices whose heights are strictly increasing, seeded with sentinel index -1 (a virtual bar of height -inf / previous-less of the first real bar). Scan i from 0 to n, treating heights[n] as a sentinel 0 so leftover bars flush.

Invariant: heights at stack indices increase. When current height is smaller than the top, the increasing run breaks. Pop index j:
- i is the first strictly shorter bar to the right of j (next less).
- the new stack top is the first strictly shorter bar to the left of j (previous less), or -1.
- the largest rectangle with height heights[j] as the shortest bar has width i - stack[-1] - 1.

Then push i. The sentinel 0 at the end forces every remaining bar to pop as if a zero-height bar sat just past the histogram.

## Why It Works

Any max rectangle has some bar that is its shortest. For that bar j, you should extend left and right until you hit a strictly shorter bar; going further would drop the height below heights[j]. The monotonic stack finds, for every j, those two nearest-strictly-less indices in amortized O(1). Equal bars stay on the stack when we use a strict '>' pop; the leftmost equal still expands across the run when it finally pops, so area is not undercounted.

## Walkthrough

heights = [3, 2, 4, 1]. Sentinel current=0 at i=4. stack starts at [-1].

i=0, current=3: increasing, push 0. stack=[-1, 0]
i=1, current=2: 3 > 2, pop 0. height=3, previous less=-1, width=1-(-1)-1=1, area=3.
  push 1. stack=[-1, 1]
i=2, current=4: 2 > 4? no. push 2. stack=[-1, 1, 2]
i=3, current=1: 4 > 1, pop 2. height=4, previous less=1, width=3-1-1=1, area=4.
  2 > 1, pop 1. height=2, previous less=-1, width=3-(-1)-1=3, area=6.
  push 3. stack=[-1, 3]
i=4, current=0: 1 > 0, pop 3. height=1, width=4-(-1)-1=4, area=4.

Max is 6, the rectangle of height 2 spanning the first three bars. The pop of index 1 is the key: right bound i=3 (the bar of 1) and left bound -1, so width 3.

## Complexity

Time: O(n)

Space: O(n)

## Alternative Approaches

Divide and conquer: the min bar splits the range; the answer is max(min*width, left, right). Average O(n log n), worst O(n^2) on sorted input. Segment trees can find range minima in O(n log n). The monotonic stack is the expected interview solution.

## Edge Cases

- All bars equal: the full width times that height, produced when the sentinel pops the leftmost bar.
- Single bar: area equals its height.
- Strictly decreasing: each pop has width 1 until later shorter sentinels widen shorter bars.
- Zeros in the middle split the histogram; a 0 pops everything and then sits as a previous-less wall.
- Empty input: loop runs once with sentinel 0 and stack [-1], area 0.

## Common Mistakes

- Forgetting the trailing 0 sentinel, which leaves the increasing suffix unprocessed.
- Using width = i - popped_index instead of i - new_top - 1, which ignores how far left the bar can extend.
- Omitting the -1 left sentinel, so the first pop has no previous-less index.
- Popping on >= vs > inconsistently without checking equal-height runs.
- Mutating the input by appending 0 if the caller still needs the original array.

## Interview Takeaway

For each popped bar, the current index is next-less and the new stack top is previous-less; width is the gap between those two sentinels.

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
