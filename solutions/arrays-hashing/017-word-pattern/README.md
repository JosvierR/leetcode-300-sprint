# 017. Word Pattern

LeetCode: https://leetcode.com/problems/word-pattern/

Difficulty: Easy

Pattern: Arrays & Hashing

Personal Status: TODO

## Problem in Plain English

A pattern string is a template of letters, and a sentence is a template of words. They match when there is a bijection: each pattern letter always stands for the same word, and each word is claimed by only one letter. Lengths after splitting the sentence must agree with the pattern length or the answer is immediately false.

## Pattern Recognition

Same bijection idea as isomorphic strings, except the right-hand side is tokens rather than characters. Split once, then maintain pattern->word and word->pattern. A length mismatch is a cheap reject before any hashing.

## Brute Force Approach

If the pattern has k distinct letters, try every injection into the set of distinct words and test the generated sentence. Factorial in the number of distinct tokens. Sorting both sides and comparing uniqueness counts also fails, because it ignores order.

### Complexity

Time: O(k!)

Space: O(k)

## Optimal Approach

Split s on whitespace into words. If the token count differs from len(pattern), return False. Then zip letters with words. On a conflict in either dictionary, return False. Recording both directions in the same loop is enough; there is no second pass.

## Why It Works

The pattern is a coloring of positions. Two positions must have the same word exactly when they have the same pattern letter. That is the definition of a bijection between the letter set and the word set, pulled back to the sequence. split() produces the word sequence; the two maps enforce the two directions of that bijection.

## Walkthrough

pattern = 'xyx', s = 'red blue red'. After split, three tokens match three letters. x->red and red->x, then y->blue and blue->y, then x again with red, which matches both maps. True. Now s = 'red blue blue': the third letter is x, which is bound to red, but the third word is blue, so char_to_word fails. The case 'xyx' vs 'red red red' fails the other way: y tries to claim red, but red already belongs to x.

## Complexity

Time: O(n)

Space: O(k)

## Alternative Approaches

After the length check, `len(set(zip(pattern, words))) == len(set(pattern)) == len(set(words))` is a compact bijection test. The two-map loop is easier to explain and debug.

## Edge Cases

- Pattern and token counts disagree, including extra spaces producing a different split
- Single-letter pattern with a single word
- All pattern letters identical, so every word must be the same
- All words identical, so the pattern must be a single repeated letter
- A word that looks like a pattern letter, such as the word 'a' under pattern 'a'

## Common Mistakes

- Using str.split(' ') vs split() inconsistently when thinking about multiple spaces
- One dictionary only, which lets two letters share a word
- Zipping without a length check, which silently truncates
- Comparing Counter(pattern) to Counter(words) and ignoring positions

## Interview Takeaway

Word pattern is isomorphic strings with tokens: split, then bijection both ways.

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
