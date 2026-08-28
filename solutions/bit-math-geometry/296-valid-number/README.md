# 296. Valid Number

LeetCode: https://leetcode.com/problems/valid-number/

Difficulty: Hard

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Decide whether a string is a valid decimal number: optional leading and trailing spaces, optional sign, an integer or decimal significand, and an optional exponent (e or E plus an integer with optional sign). A significand needs at least one digit; a decimal point may sit before, after, or between digits, but only once and never after the exponent. An exponent, if present, needs its own digits.

## Pattern Recognition

Linear scan with a handful of boolean flags that encode a DFA: seen_digit, seen_dot, seen_exp. Each character is a digit, a sign, a dot, an exponent marker, or illegal. The flags plus the previous character constrain where signs and dots may appear. After the exponent marker, seen_digit is reset so the exponent is forced to contain a digit.

## Brute Force Approach

Hand the string to a language-level float parser and catch exceptions. That accepts values this problem rejects (empty exponent, hex, infinity) depending on the language, so it is not a spec-faithful parser. A fully drawn DFA with named states is the other complete approach.

### Complexity

Time: O(n)

Space: O(1)

## Optimal Approach

Strip ends. Reject the empty string. Scan: digits set seen_digit. A sign is legal only at index 0 or immediately after e/E. A dot is legal only if none was seen yet and we are still in the significand (not after exp). An e/E is legal only once and only after a significand digit; then clear seen_digit. Any other character fails. At the end, seen_digit must be True so both a lone '.' and a trailing 'e' fail.

## Why It Works

The language of valid numbers is regular. The flags are a compact state: whether the integer/fraction part already has a digit, whether a dot was used, whether we have entered the exponent, and whether the current section (significand vs exponent) already has a digit. Resetting seen_digit on 'e' switches the digit requirement onto the exponent without a second counter. Signs are not digits and must be pinned to section starts; a second sign in the same section has a previous character that is not e/E, so it is rejected.

## Walkthrough

'2e10': digit, e (reset digit flag), digits -> True. ' -90e3 ': strip to '-90e3'; sign at 0, digits, e, digit -> True. '1e': e resets seen_digit, end with False. '.': dot, never a digit -> False. 'e3': e with seen_digit still False -> False. '+.': sign, dot, no digit -> False. '95a54e53': 'a' is illegal. Also '.1' True, '3.' True, '46.e3' True, '.e1' False (e before any digit), '3e+' False (sign after e but no digit), '99e2.5' False (dot after exp).

## Complexity

Time: O(n)

Space: O(1)

## Alternative Approaches

An explicit state machine (start, signed_significand, integer, decimal, exp_start, exp_signed, exp_digits) with a transition table is the same parser, just more states. Regex can work but is harder to get complete and is usually banned or discouraged in interviews.

## Edge Cases

- Leading/trailing spaces around an otherwise valid number
- Significand that is only a dot, or sign plus dot, with no digit
- Exponent with a sign but no digits, or exponent with a decimal point
- Integer with a trailing dot ('3.') and fraction with a leading dot ('.1')
- Multiple signs, multiple dots, or letters inside the token
- Empty string or whitespace-only string

## Common Mistakes

- Allowing 'e3' because digits appear after e, forgetting the significand also needs a digit
- Leaving seen_digit True across e, which wrongly accepts '1e'
- Allowing a dot after the exponent ('1e2.0')
- Treating '+' or '-' in the middle of digits as legal
- Using float(s) and accidentally accepting 'inf', 'nan', or blanks

## Interview Takeaway

Valid-number parsing is a DFA: flags for digit/dot/exp, reset the digit flag at e, and require a digit when the scan ends.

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
