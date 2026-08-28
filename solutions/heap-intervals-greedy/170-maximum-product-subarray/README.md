# 170. Maximum Product Subarray

LeetCode: https://leetcode.com/problems/maximum-product-subarray/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Return the maximum product of any non-empty contiguous slice. Negatives and zeros appear, so a slice that looks bad (very negative) can become the winner after one more negative, and a zero kills every product that includes it.

## Pattern Recognition

Kadane for products, but you must track both the maximum and the minimum product ending at the current index. The min is kept because a later negative will flip it into a candidate maximum. Snapshot both old values before updating, or a sequential overwrite uses the new max to compute the min.

## Brute Force Approach

For every L, R multiply nums[L..R]. Zeros and negatives fall out naturally. O(n^2).

### Complexity

Time: O(n^2)

Space: O(1)

## Optimal Approach

best = max_ending = min_ending = nums[0]. For each later value, form the triple (value, max_ending*value, min_ending*value). The new max_ending is the max of that triple; the new min_ending is the min. Then best = max(best, max_ending). Starting a slice at value handles zeros (the products become 0, and value itself may restart) and sign flips.

## Why It Works

The best product ending at i is one of three things: nums[i] alone, (best product ending at i-1)*nums[i], or (worst product ending at i-1)*nums[i]. The third option exists because if nums[i] is negative, the worst (most negative) prefix product becomes the best. If nums[i] is zero, both products collapse to 0 and the next index starts fresh. The global answer is the max of the ending-here maxima, including the first element so a length-1 array is covered.

## Walkthrough

nums = [2, -5, 3, -1].
Start max=2, min=2, best=2.
-5: candidates (-5, 2*-5=-10, 2*-5=-10) -> max=-5, min=-10, best=2.
3: candidates (3, -5*3=-15, -10*3=-30) -> max=3, min=-30, best=3. The slice [3] restarts after the negative.
-1: candidates (-1, 3*-1=-3, -30*-1=30) -> max=30, min=-3, best=30.
The min -30 was the whole prefix 2*-5*3; multiplying by the closing -1 flipped it into 30, the full array. That is why the min must ride along.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Split the array on zeros and, for each zero-free piece, compare the full product, the product after dropping the prefix through the first negative, and the product after dropping the suffix through the last negative. Same O(n), more casework.

## Edge Cases

- Single element, including 0 or a negative: return that element.
- A zero in the middle: products on either side are independent; max_ending and min_ending both become 0 at the zero, then restart.
- Two negatives wrapping positives: the min-product path is what captures the sign flip.
- Odd count of negatives: the max product may exclude one negative (the algorithm does this by restarting at a local value).
- All zeros: answer 0.

## Common Mistakes

- Tracking only the max product, which misses the sign-flip from a stored negative min.
- Updating max_ending first and then using that new value when computing min_ending; both must come from the previous step (the candidates tuple avoids this).
- Initializing best to 0, failing when the array is all negative and has odd length.
- Using addition Kadane instead of multiplication, or resetting on negative as if negatives were always harmful.

## Interview Takeaway

Max product subarray keeps both the min and max product ending here, because a negative turns the min into the next max.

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
