# 016. Isomorphic Strings

LeetCode: https://leetcode.com/problems/isomorphic-strings/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

Two strings are isomorphic when you can rename the letters of the first into the second without collisions. Each source character must always produce the same target character, and two different source characters cannot share a target. The mapping is a bijection on the characters that actually appear.

## Pattern Recognition

This is a one-to-one correspondence check. One map is not enough: s->t catches a character that tries to mean two different things, but you still need t->s so two source characters cannot collapse onto the same target. Zip the strings and reject the first conflict.

## Brute Force Approach

Try every possible substitution from the alphabet of s onto the alphabet of t and test whether applying it reproduces t. That search is exponential in the number of distinct characters. A slightly cheaper brute force encodes each string by the first index where each character appears and compares the encodings, which is already close to the linear solution.

### Complexity

Time: O(k!)

Space: O(k)

## Optimal Approach

Walk both strings in lockstep. For characters source and target at the same index, look up source in s_to_t. If it is already bound to a different target, fail. Look up target in t_to_s. If it is already bound to a different source, fail. Otherwise record both directions. If the scan finishes, the mapping is a consistent bijection.

## Why It Works

A function from s-characters to t-characters is an isomorphism of strings exactly when it is well-defined (same source, same target) and injective (different sources, different targets). Injectivity of a finite map is equivalent to the reverse map also being a function, so the second dictionary is the injectivity check. Positions never need random access: a conflict, if it exists, appears at the first index that violates one of those two rules.

## Walkthrough

s = 'abca', t = 'zxyz'. Index 0 binds a->z and z->a. Index 1 binds b->x and x->b. Index 2 binds c->y and y->c. Index 3 sees a again; s_to_t[a] is z, which matches the current target, and t_to_s[z] is a, so the pair is consistent. Result True. Contrast s = 'abca', t = 'zxzy': at index 2, c wants z, but z is already reverse-mapped to a, so t_to_s rejects it. Two sources cannot share z.

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

Encode each string by the first index of every character (`paper` and `title` both become `0,1,2,3,1`) and compare the two encodings. Same linear scan, slightly more opaque in an interview.

## Edge Cases

- Equal strings, including the empty pair
- Every character distinct in both strings
- One character mapped onto itself mixed with real substitutions
- Same length but a many-to-one collapse such as 'ab' vs 'aa'
- A later repeat that disagrees with an earlier binding

## Common Mistakes

- Keeping only s->t, which accepts 'ab' -> 'aa'
- Comparing sets of characters instead of positional pairing
- Forgetting that a character may legally map to itself
- Using one shared map keyed by both alphabets, which collides when s and t share letters with different roles

## Interview Takeaway

Isomorphism of strings is a bijection check: two maps, one for each direction, updated on the same pass.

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
