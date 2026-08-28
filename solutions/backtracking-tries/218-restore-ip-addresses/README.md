# 218. Restore IP Addresses

LeetCode: https://leetcode.com/problems/restore-ip-addresses/

Difficulty: Medium

Pattern: Backtracking & Tries

Personal Status: TODO

## Problem in Plain English

Insert three dots into a digit string to form a valid IPv4 address: exactly four parts, each 1-3 digits, integer value 0 to 255, and no leading zero unless the part is exactly 0.

## Pattern Recognition

Partition backtracking with a numeric constraint. Choice: take 1, 2, or 3 characters as the next part. Constraint: the slice is a legal octet, and after four parts you must have consumed the whole string. Recurse, undo. Length pruning: leftover digits must sit between remaining_slots and 3*remaining_slots.

## Brute Force Approach

Try every way to place three cuts. There are O(n^3) cut triples for n <= 12, then validate. Backtracking with early invalid octets is the same search with a clearer story.

### Complexity

Time: O(1)

Space: O(1)

## Optimal Approach

DFS with a parts list. If four parts are already chosen, accept only when index == n. Otherwise try lengths 1..3, validate the slice (leading-zero rule and 0..255), push, recurse, pop. Bound leftover digits against remaining slots so hopeless tails die immediately.

## Why It Works

An IP is a 4-partition of the string with a local validity predicate on each piece. Leading zeros are illegal because '01' is not a canonical octet; '0' itself is allowed. Consuming exactly n characters with exactly four pieces is the global constraint.

## Walkthrough

s = '11011'.

- 1 | 1 | 0 | 11 -> 1.1.0.11 valid.
- 1 | 1 | 01 | 1 invalid (leading zero on 01).
- 1 | 10 | 1 | 1 -> 1.10.1.1 valid.
- 11 | 0 | 1 | 1 -> 11.0.1.1 valid.
- 11 | 0 | 11 would be three parts only.
- 110 as a first part: leftover 2 digits cannot fill 3 slots.

Three addresses. n is at most 12, so the 3^4 tree is tiny.

## Complexity

Time: O(1)

Space: O(1)

## Edge Cases

- Length < 4 or > 12 cannot form four 1-3 digit parts.
- A part '0' is legal; '00' and '01' are not.
- 255 is legal; 256 is not.
- All zeros: '0.0.0.0' from '0000'.

## Common Mistakes

- Allowing leading zeros on multi-digit parts.
- Using int(piece) <= 255 but accepting '00' because int('00')==0.
- Returning a part count other than 4, or leftover unused digits.

## Interview Takeaway

Restore IP: 1-3 digits per part, no leading zero unless the part is 0, value 0-255, exactly four parts covering the string.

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
