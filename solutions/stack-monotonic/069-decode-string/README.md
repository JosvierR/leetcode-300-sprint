# 069. Decode String

LeetCode: https://leetcode.com/problems/decode-string/

Difficulty: Medium

Pattern: Stack & Monotonic Stack

Personal Status: TODO

## Problem in Plain English

Encoded strings mix letters with k[substring] meaning 'repeat that substring k times'. Encodings nest. Multi-digit k is allowed. Decode to the fully expanded string.

## Pattern Recognition

Nested brackets are a stack. At each '[', freeze the string built so far and the repeat count; inside the brackets, start a fresh current string. At ']', repeat the inner string and append it to the frozen outer string.

## Brute Force Approach

Repeatedly find the innermost k[...] with a scan and replace it in the string until no brackets remain. Each pass copies the whole string.

### Complexity

Time: O(n * output)

Space: O(output)

## Optimal Approach

One left-to-right pass with two stacks. Digits accumulate into k (because counts can be 10+). On '[': push k and the current string, then reset both. On a letter: append to current. On ']': pop the count, expand current that many times, and concatenate onto the popped outer string. That concatenation becomes the new current, which may itself sit inside a further pair.

## Why It Works

Each bracket pair is a frame: an outer prefix plus a pending multiplier. The two stacks restore that frame exactly when the matching closer arrives. Letters always belong to the innermost unfinished frame, which is `current`.

## Walkthrough

s = '2[ab3[c]]'

- '2': k=2
- '[': push count 2, push string ''. current='', k=0
- 'a','b': current='ab'
- '3': k=3
- '[': push count 3, push 'ab'. current='', k=0
- 'c': current='c'
- ']': 'c'*3='ccc', outer='ab' -> current='abccc'
- ']': 'abccc'*2='abcccabccc', outer='' -> current='abcccabccc'

Answer 'abcccabccc'.

## Complexity

Time: O(output)

Space: O(output)

## Alternative Approaches

A recursive descent parser: parse() consumes letters, or a number plus bracketed recursive parse. Same complexity; the two-stack version is the usual iterative interview write-up.

## Edge Cases

- Nested encodings.
- Multi-digit counts such as 10[a].
- Letters outside any brackets.
- k[empty] if it appears; repeating an empty inner string.

## Common Mistakes

- Treating k as a single digit, so 12[a] becomes 1 and 2[a].
- Forgetting to reset k after '['.
- Using one stack and mixing ints with strings without a clear protocol.
- Reversing concatenation order: inner expansion must append to the outer prefix, not prepend.

## Interview Takeaway

On '[' save (prefix, k) and start a new inner string; on ']' repeat the inner string and glue it back onto the saved prefix.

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
