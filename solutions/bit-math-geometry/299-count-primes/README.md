# 299. Count Primes

LeetCode: https://leetcode.com/problems/count-primes/

Difficulty: Medium

Pattern: Bit Manipulation / Math / Geometry

Personal Status: TODO

## Problem in Plain English

Count how many primes are strictly less than n. 0 and 1 are not prime. n itself is excluded even if it is prime. For n <= 2 the answer is 0.

## Pattern Recognition

Sieve of Eratosthenes. Allocate a boolean table for 0..n-1, mark 0 and 1 composite, then for each remaining prime p, mark multiples p*p, p*p+p, ... as composite. Counting True entries at the end is the number of primes in [2, n).

## Brute Force Approach

For each candidate k from 2 to n-1, trial-divide k by every integer up to sqrt(k). That is about n * sqrt(n) work and will not pass large n.

### Complexity

Time: O(n sqrt(n))

Space: O(1)

## Optimal Approach

If n <= 2, return 0. Create is_prime of length n, all True except indices 0 and 1. Let factor run while factor * factor < n. When is_prime[factor] is still True, factor is prime; start crossing off at factor*factor (smaller multiples were already hit by smaller primes) with step factor. Finally return the sum of the boolean table (True counts as 1).

## Why It Works

Every composite m < n has a prime factor p <= sqrt(m) < n, so m is marked when that p is processed. Starting at p*p is safe because any smaller multiple k*p with k < p was already marked when k's smallest prime factor ran. The table length n with indices 0..n-1 naturally excludes n, matching 'strictly less than n'.

## Walkthrough

n = 10. Table for 0..9. factor 2 marks 4,6,8. factor 3 marks 9 (3*3); 6 was already marked. factor 4: 16 is not < 10, loop ends. Remaining True: 2,3,5,7. Count 4. n = 2: no primes < 2, return 0. n = 3: only 2.

## Complexity

Time: O(n log log n)

Space: O(n)

## Alternative Approaches

A linear sieve (smallest-prime-factor table) also runs in O(n) and generates each composite once. The classic Eratosthenes sieve is the expected interview solution. Wheel factorization and bit-packed sieves are optimization trivia.

## Edge Cases

- n <= 2, answer 0
- n = 3, answer 1 (just 2)
- n itself prime, must not be counted
- Large n where starting the inner loop at p*p matters for speed

## Common Mistakes

- Sieving through n inclusive and counting n when it is prime
- Starting the inner loop at 2*p instead of p*p (correct but slower)
- Using n % k checks without a sieve
- Marking even numbers only and forgetting odd composites

## Interview Takeaway

Primes strictly below n are a sieve of length n: mark multiples of each prime starting at p^2, then count the flags.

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
