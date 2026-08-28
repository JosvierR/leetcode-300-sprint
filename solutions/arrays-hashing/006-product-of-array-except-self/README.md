# 006. Product of Array Except Self

LeetCode: https://leetcode.com/problems/product-of-array-except-self/

Difficulty: Medium

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Build a new array where index i holds the product of every element except nums[i]. You must do it in linear time without using division, so a zero in the input cannot be handled by 'total product divided by nums[i]'.

## Pattern Recognition

Prefix and suffix products. The product of everyone except i is (product of nums[0..i-1]) times (product of nums[i+1..n-1]). Compute left products into the output on a forward pass, then multiply right products on a backward pass, keeping only a running scalar for the side you are scanning.

## Brute Force Approach

For each index i, loop over all j != i and multiply. Zeros fall out naturally, but you do Theta(n) work per index. Division of the full product by nums[i] looks tempting and fails when nums[i] is 0, and it is banned by the problem even when it would work.

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

Allocate the answer filled with ones. Forward: maintain prefix = product of everything strictly left of i. Write prefix into result[i], then multiply prefix by nums[i]. After this pass, result[i] is the left product (1 at index 0). Backward: maintain suffix = product of everything strictly right of i. Multiply result[i] by suffix, then multiply suffix by nums[i]. When both passes finish, result[i] is left * right.

## Why It Works

Multiplication is associative, so splitting the excluded-self product into a left prefix and a right suffix is exact. The forward pass establishes result[i] = nums[0]*...*nums[i-1] with the invariant that prefix holds that same product just before the write. The backward pass multiplies in nums[i+1]*...*nums[n-1] while suffix holds that product. No element is ever multiplied into its own output slot. Extra memory besides the output is two scalars. Zeros: a single zero sits in one position; that index gets the product of the others (neither prefix nor suffix includes it), and every other index gets a 0 from the side that contains the zero. Two or more zeros make every output 0.

## Walkthrough

nums = [2, 3, 4, 5]. Forward: prefix=1, result = [1, _, _, _], prefix becomes 2; result = [1, 2, _, _], prefix 6; result = [1, 2, 6, _], prefix 24; result = [1, 2, 6, 24], prefix 120. Backward: suffix=1, result[3] *= 1 -> 24, suffix=5; result[2] *= 5 -> 30, suffix=20; result[1] *= 20 -> 40, suffix=60; result[0] *= 60 -> 60, suffix=120. Output [60, 40, 30, 24], which is 3*4*5, 2*4*5, 2*3*5, 2*3*4.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Two extra arrays L[i] and R[i] make the same math more obvious at the cost of O(n) extra space: answer[i] = L[i] * R[i]. Division of the full product works only when there are no zeros and is not allowed here.

## Edge Cases

- A single zero: that index gets the product of the rest; all others get 0.
- Two or more zeros: every output entry is 0.
- Negatives: sign of each output is the product of the other signs; the algorithm does not special-case signs.
- Length 2: each output is simply the other element.

## Common Mistakes

- Dividing the total product by nums[i], which is forbidden and crashes or mis-handles zeros.
- Including nums[i] in the prefix or suffix (off-by-one on when you multiply the running product).
- Using two full extra arrays and then claiming O(1) extra space; the two-pass-into-output form is the O(1)-extra version (output does not count).
- Initializing result to zeros so the first pass writes 0 and the second pass cannot recover.

## Interview Takeaway

The product excluding i splits into a prefix and a suffix. Two running products fill the output in O(n) without division.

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
