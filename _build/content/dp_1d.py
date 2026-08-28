"""Content for sprints 226-250."""

PROBLEMS = {
    226: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        prev2, prev1 = 1, 2
        for _ in range(3, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
        return prev1
""",
        "plain": (
            "A staircase has n rungs. From the ground you may climb one rung or two rungs at a time. "
            "Count the distinct sequences of those steps that land exactly on n."
        ),
        "pattern": (
            "One-dimensional DP on prefixes of the climb. Reaching rung i is only possible from i-1 "
            "or i-2, so the count for i is the sum of the two previous counts. That is the Fibonacci recurrence."
        ),
        "brute": (
            "Recurse from n: return climb(n-1) + climb(n-2), with climb(1)=1 and climb(2)=2. "
            "The call tree recomputes the same remaining height exponentially often."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i] = number of ways to reach rung i. "
            "Transition: dp[i] = dp[i-1] + dp[i-2], because the last step is a 1 from i-1 or a 2 from i-2. "
            "Base: dp[1] = 1, dp[2] = 2. "
            "Traversal: left to right from 3 through n, so both predecessors already exist. "
            "Space: only the last two values are live, so roll them in prev2 and prev1 instead of an array of size n."
        ),
        "why": (
            "Every valid path ends in a unique last hop. Partitioning by that hop gives a complete, disjoint "
            "cover of the paths to i. No other hop length exists, so the two-term sum is exact. Rolling "
            "variables preserve the same recurrence; they just discard counts that will never be read again."
        ),
        "walkthrough": (
            "n = 5. Start prev2=1 (ways to 1), prev1=2 (ways to 2). "
            "i=3: 2+1=3, roll to (2, 3). "
            "i=4: 3+2=5, roll to (3, 5). "
            "i=5: 5+3=8, roll to (5, 8). Return 8. "
            "The eight sequences: all 1s; the four placements of a single 2 among three 1s; and the three "
            "placements of two 2s with one 1 (2+2+1, 2+1+2, 1+2+2)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "n = 1 returns 1 (only a single step)",
            "n = 2 returns 2 (1+1 or 2)",
        ],
        "mistakes": [
            "Starting the Fibonacci one index off (returning F(n) vs F(n+1))",
            "Writing a recursive solution without memo and timing out",
            "Allocating dp[n] and then indexing dp[n] when the array was sized n instead of n+1",
        ],
        "takeaway": "Climbing stairs is Fibonacci: ways(i) = ways(i-1) + ways(i-2), and two rolling integers suffice.",
        "alternatives": (
            "Full dp array of size n+1 is the same recurrence with O(n) space. Matrix exponentiation or a closed "
            "Binet formula can compute the nth Fibonacci number faster, but they are not what interviews want here."
        ),
    },
    227: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        prev2, prev1 = 0, 0
        for i in range(2, n + 1):
            curr = min(prev1 + cost[i - 1], prev2 + cost[i - 2])
            prev2, prev1 = prev1, curr
        return prev1
""",
        "plain": (
            "Each stair i has a fee cost[i] that you pay when you leave it. You may start for free on stair 0 "
            "or stair 1, then hop one or two stairs at a time. The top is one step past the last stair. "
            "Return the cheapest total fee that reaches the top."
        ),
        "pattern": (
            "Min-cost path on a line with jumps of +1 and +2. The free starts at 0 and 1 are the two legal "
            "base positions; after that every arrival pays the fee of the stair it is leaving."
        ),
        "brute": (
            "From each index recurse to i+1 and i+2, adding cost[i] on the way out, and take the min. "
            "Branching without memo is exponential, and overlapping subproblems (cheapest way to reach i) are obvious."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i] = cheapest cost to reach index i, where i == n is the top. You do not pay to stand "
            "on a stair; you pay cost[j] when you leave j toward i. "
            "Transition: dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2]). "
            "Base: dp[0] = dp[1] = 0, because either start is free. "
            "Traversal: i from 2 through n, left to right. "
            "Space: only dp[i-1] and dp[i-2] are needed, so two rolling integers."
        ),
        "why": (
            "Any cheapest path to the top has a last paid stair, either n-1 or n-2. Those two candidates "
            "already store the cheapest way to have arrived there, so adding the leave-fee and taking min "
            "is optimal substructure. Starting both dp[0] and dp[1] at zero encodes the 'start on 0 or 1' rule "
            "without a special case later."
        ),
        "walkthrough": (
            "cost = [4, 1, 6, 3, 2], top is index 5. "
            "dp[0]=0, dp[1]=0. "
            "dp[2] = min(0+1, 0+4) = 1 (leave stair 1). "
            "dp[3] = min(1+6, 0+1) = 1 (leave stair 1, skip 2). "
            "dp[4] = min(1+3, 1+6) = 4 (leave stair 3). "
            "dp[5] = min(4+2, 1+3) = 4 (leave stair 3, skip 4). Return 4. "
            "One realizing path: start at 1 (pay 1), jump to 3 (pay 3), jump to the top."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Exactly two stairs: answer is min(cost[0], cost[1]), since you start on one and jump to the top",
            "A cheap last stair that you still skip because paying the previous two-step is better",
        ],
        "mistakes": [
            "Forcing a start only at index 0",
            "Paying cost[i] on arrival instead of on departure, which double-counts or misses the top",
            "Returning dp[n-1] instead of dp[n] (the top sits one past the last paid stair)",
        ],
        "takeaway": "Min-cost climbing starts free at 0 or 1; dp[i] is min of leaving i-1 or i-2, and the answer is the top, not the last stair.",
        "alternatives": (
            "Backward: dp[i] = cost[i] + min(dp[i+1], dp[i+2]) with dp[n]=0, then answer min(dp[0], dp[1]). "
            "Same O(n) time; the forward form above makes the free starts more obvious."
        ),
    },
    228: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0
        for value in nums:
            prev2, prev1 = prev1, max(prev1, prev2 + value)
        return prev1
""",
        "plain": (
            "Houses sit in a line, each holding some cash. Robbing two neighbors alerts the police. "
            "Pick a subset with no two adjacent houses that maximizes the total."
        ),
        "pattern": (
            "Classic 'take or skip' DP on a line. The adjacency constraint means the decision at house i "
            "only depends on the best totals for the prefixes ending just before i and two before i."
        ),
        "brute": (
            "Recurse down the houses: skip i, or take i and skip i+1. Without memo the tree is exponential. "
            "You can also generate all 2^n subsets and reject those with an adjacent pair."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: after processing the first i houses, prev1 is the best total using that prefix and prev2 "
            "is the best total using the prefix of length i-1. Equivalently dp[i] = max money from nums[:i]. "
            "Transition: skip the current house (keep prev1) or take it (prev2 + value). "
            "Base: empty prefix is 0, so both rollers start at 0. "
            "Traversal: left to right through the houses. "
            "Space: two integers; the full dp array is unnecessary."
        ),
        "why": (
            "An optimal plan either includes house i or it does not. If it includes i, it cannot include i-1, "
            "so it is optimal-on-the-prefix-before-i-1 plus nums[i]. If it excludes i, it is already optimal "
            "on the prefix through i-1. Those two options cover every feasible plan. The max of them is therefore "
            "optimal for the longer prefix."
        ),
        "walkthrough": (
            "nums = [6, 2, 8, 3, 9]. Start prev2=0, prev1=0. "
            "6: max(0, 0+6)=6, rollers (0, 6). "
            "2: max(6, 0+2)=6, rollers (6, 6). "
            "8: max(6, 6+8)=14, rollers (6, 14). "
            "3: max(14, 6+3)=14, rollers (14, 14). "
            "9: max(14, 14+9)=23, rollers (14, 23). Return 23, from houses 6, 8, and 9 (indices 0, 2, 4)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "A single house: take it",
            "Two houses: take the larger",
            "A long run of zeros mixed with one large house",
        ],
        "mistakes": [
            "Using dp[i-1] + nums[i] instead of dp[i-2] + nums[i] (adjacent take)",
            "Off-by-one on whether dp[i] means 'ending at i' or 'using the first i houses'",
            "Initializing the first two houses incorrectly when writing an explicit array",
        ],
        "takeaway": "House robber is take-or-skip: dp[i] = max(skip = dp[i-1], take = dp[i-2] + nums[i]).",
        "alternatives": (
            "Explicit dp[i] = max(dp[i-1], dp[i-2] + nums[i]) with dp[0]=nums[0], dp[1]=max(nums[0], nums[1]). "
            "Same answer, O(n) extra space."
        ),
    },
    229: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev2, prev1 = 0, 0
            for value in houses:
                prev2, prev1 = prev1, max(prev1, prev2 + value)
            return prev1

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))
""",
        "plain": (
            "Same adjacency rule as house robber, except the houses stand in a circle: the first and the last "
            "are neighbors too. Maximize cash without robbing any two adjacent houses, including that wrap-around pair."
        ),
        "pattern": (
            "Circular constraint reduced to two linear robber runs. Because the first and last cannot both be "
            "taken, the global answer is the better of 'rob the line that drops the last house' and 'rob the line "
            "that drops the first house'."
        ),
        "brute": (
            "Try every subset that respects both linear adjacency and the wrap-around pair. Exponential. "
            "Memoized recursion that tracks whether house 0 was taken is the same idea as the two-range split, with more state."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "Reuse the linear house-robber DP (state / transition / base / left-to-right / two rollers) on two ranges. "
            "Range A is nums[0..n-2] (may take the first, never the last). "
            "Range B is nums[1..n-1] (may take the last, never the first). "
            "Answer max(rob(A), rob(B)). "
            "Base of the circle: if n == 1 the two ranges would both be empty, so return nums[0] directly."
        ),
        "why": (
            "In any feasible circular plan, at least one of house 0 and house n-1 is skipped. Conditioning on "
            "which end is forbidden turns the circle into a line, where the linear recurrence is already optimal. "
            "Taking the max of the two conditioned problems recovers the best plan that could have existed on the circle. "
            "Plans that skip both ends are feasible in both ranges and are therefore not missed, only duplicated."
        ),
        "walkthrough": (
            "nums = [4, 8, 2, 9, 3]. n=5, so compare rob([4, 8, 2, 9]) and rob([8, 2, 9, 3]). "
            "First range: 4; max(4,8)=8; max(8,4+2)=8; max(8,8+9)=17. "
            "Second range: 8; max(8,2)=8; max(8,8+9)=17; max(17,8+3)=17. "
            "Answer 17 (houses 8 and 9). Taking 4 with 9 is only 13; taking 4 with 2 and 3 is 9; the wrap 4+3 is illegal with nothing in between that beats 17."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "One house: must return that house, not zero",
            "Two houses: answer is the larger; each linear run is a singleton",
            "All houses equal: skip every other, and the circle just forbids taking both ends",
        ],
        "mistakes": [
            "Running linear rob on the whole array and hoping the wrap takes care of itself",
            "Forgetting the n == 1 guard, which makes both slices empty and returns 0",
            "Excluding both ends always (nums[1:-1]) and missing a plan that uses exactly one end",
        ],
        "takeaway": "Circular house robber is max(linear rob without the last, linear rob without the first).",
        "alternatives": (
            "One pass that tracks four rolling values: best-with-first-forced-skip vs best-with-first-taken, "
            "then reject a taken-first plan that also took the last. The two-call split is easier to get right."
        ),
    },
    230: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def longestPalindrome(self, s: str) -> str:
        start, best = 0, 1

        def expand(left: int, right: int) -> None:
            nonlocal start, best
            while left >= 0 and right < len(s) and s[left] == s[right]:
                length = right - left + 1
                if length > best:
                    start, best = left, length
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return s[start : start + best]
""",
        "plain": (
            "Return any longest contiguous slice of s that reads the same forwards and backwards. "
            "A single character is always a palindrome, so the answer is never empty for a non-empty string."
        ),
        "pattern": (
            "Expand around center. Every palindrome has a unique center: a character (odd length) or a gap "
            "between two characters (even length). Growing left and right while the ends match enumerates all of them "
            "in O(n^2). That is the interview default; a DP boolean table is the same complexity with more memory."
        ),
        "brute": (
            "Check every substring s[i..j] for palindrome by a two-pointer scan. O(n^2) substrings times O(n) checks."
        ),
        "brute_complexity": ("O(n^3)", "O(1)"),
        "optimal": (
            "For each index i, expand an odd palindrome centered at i (left=i, right=i) and an even palindrome "
            "centered at (i, i+1). While s[left]==s[right], the window is a palindrome; record it if it beats "
            "the best length, then step left-1 and right+1. "
            "There is no DP array here: the 'state' is the current (left, right) window, the transition is "
            "'grow if the next pair matches', the bases are the n odd seeds and n-1 even seeds, and the "
            "traversal is every center from left to right. Space is O(1) besides the output slice."
        ),
        "why": (
            "A palindrome is determined by its center and its radius. Every palindromic substring has exactly "
            "one center of the odd or even kind, so visiting all 2n-1 centers and growing until a mismatch "
            "enumerates each palindrome once. Keeping only the longest start and length is enough because "
            "the problem asks for one substring, not all of them."
        ),
        "walkthrough": (
            "s = 'ababd'. Centers in order: "
            "'a'; even 'ab' fails. "
            "'b' grows to 'aba' (indices 0..2), best becomes 3. Even 'ba' fails. "
            "'a' grows to 'bab' (indices 1..3), length 3 does not replace. Even 'ab' fails. "
            "'b'; even 'bd' fails. "
            "'d'. Return s[0:3] = 'aba' (first longest; 'bab' is the same length)."
        ),
        "complexity": ("O(n^2)", "O(1)"),
        "edges": [
            "Single character",
            "Entire string is a palindrome",
            "No even palindrome (all unique adjacent pairs), answer is any longest odd one, often length 1",
            "Two equal longest palindromes; returning either is accepted",
        ],
        "mistakes": [
            "Expanding only odd centers and missing 'aa'",
            "Updating best on >= instead of > and unnecessarily rewriting a same-length answer, which is fine, "
            "but using a broken length formula right-left without +1 is not",
            "Building a new string on every expand instead of storing indices",
        ],
        "takeaway": "Longest palindromic substring: expand around 2n-1 centers; it is the O(n^2) interview answer.",
        "alternatives": (
            "DP: let pal[i][j] be true when s[i..j] is a palindrome. "
            "State pal[i][j] = (s[i]==s[j]) and (j-i < 2 or pal[i+1][j-1]). "
            "Base: every pal[i][i] is true, and pal[i][i+1] is true when the two chars match. "
            "Traversal: increasing length, so the inner pair is already filled. "
            "O(n^2) time and O(n^2) space; use it to show you know interval DP, then prefer expand. "
            "Manacher's algorithm is O(n) and is not expected."
        ),
    },
    231: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0

        def expand(left: int, right: int) -> None:
            nonlocal count
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1

        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return count
""",
        "plain": (
            "Count how many contiguous slices of s are palindromes. Every single character counts, and overlapping "
            "palindromes each count separately ('aaa' contributes 6, not 1)."
        ),
        "pattern": (
            "Same expand-around-center engine as longest palindromic substring, except every successful growth "
            "increments a counter instead of tracking a best window."
        ),
        "brute": (
            "Test every s[i..j] with two pointers. Correct, O(n^3). The DP table pal[i][j] from the sibling "
            "problem counts in O(n^2) time and O(n^2) space."
        ),
        "brute_complexity": ("O(n^3)", "O(1)"),
        "optimal": (
            "State of an expansion: the open palindrome (left, right). "
            "Transition: if the next outer pair matches, that larger window is a new palindrome; add one and grow. "
            "Base: n odd seeds (i, i) and n-1 even seeds (i, i+1). Each seed of length 1 or 2 that already matches "
            "is a palindrome. "
            "Traversal: every center, expanding until a mismatch or the string border. "
            "Space: O(1) extra; no table."
        ),
        "why": (
            "Each palindromic substring has one center. Counting once per successful expansion therefore counts "
            "each palindrome once. Stopping at the first mismatch is safe because a longer window through a "
            "failed pair cannot be a palindrome."
        ),
        "walkthrough": (
            "s = 'abaa'. Odd centers: 'a'; 'b' grows to 'aba'; 'a'; 'a'. Even centers: 'ab' no; 'ba' no; 'aa' yes. "
            "The six palindromes are the four singles, 'aba', and 'aa'."
        ),
        "complexity": ("O(n^2)", "O(1)"),
        "edges": [
            "Empty string counts 0; a single char counts 1",
            "All characters equal: every substring is a palindrome, count is n(n+1)/2",
            "No repeats: count equals n",
        ],
        "mistakes": [
            "Returning the length of the longest palindrome instead of the count",
            "Forgetting even-length expansions",
            "Counting only maximal palindromes and skipping the nested ones inside them",
        ],
        "takeaway": "Palindromic substring count is expand-around-center: every successful grow is one palindrome.",
        "alternatives": (
            "Boolean DP pal[i][j] as in longest palindrome; increment the answer whenever a cell is true. "
            "Same O(n^2) time, O(n^2) space. Manacher can count in O(n) from the radius array; skip it in interviews."
        ),
    },
    232: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        prev2, prev1 = 1, 1
        for i in range(1, len(s)):
            curr = 0
            if s[i] != "0":
                curr += prev1
            two = int(s[i - 1 : i + 1])
            if 10 <= two <= 26:
                curr += prev2
            prev2, prev1 = prev1, curr
        return prev1
""",
        "plain": (
            "A mapping 1->A ... 26->Z turns a digit string into letters. A decoding is a split of the string "
            "into tokens of one digit (1-9) or two digits (10-26). Count how many splits exist. Zeros cannot "
            "stand alone, and 0X is never a valid two-digit token unless it is impossible anyway (only 10 and 20 work)."
        ),
        "pattern": (
            "Decode / climb-stairs DP with extra validity filters. Ways to finish a prefix come from a legal "
            "one-digit tail or a legal two-digit tail. Invalid zeros zero out a branch instead of adding it."
        ),
        "brute": (
            "Recurse on the remaining suffix: take one digit if it is 1-9, take two if they form 10-26. "
            "Memoize on the start index or the DP below will recompute the same suffix exponentially."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i] = number of ways to decode the prefix s[:i] (length i). "
            "Transition: if s[i-1] is 1-9, add dp[i-1]; if s[i-2:i] is 10-26, add dp[i-2]. "
            "Base: dp[0] = 1 (one way to decode the empty prefix). dp[1] = 1 if s[0] != '0', else 0. "
            "Traversal: i from 2 through n, left to right. "
            "Space: two rolling integers prev2=dp[i-2], prev1=dp[i-1]. "
            "Zeros: a '0' contributes nothing as a single; it only survives as part of 10 or 20. '30', '01', "
            "and a leading zero make curr stay 0 and poison every later prefix."
        ),
        "why": (
            "A decoding of the prefix of length i ends in either one or two digits. Those two cases are disjoint "
            "and cover every split. If a case is an illegal token, it simply does not extend any decoding of the "
            "shorter prefix, which is how zeros wipe the count instead of being special-cased as a third recurrence."
        ),
        "walkthrough": (
            "s = '1203'. "
            "Empty prefix: 1 way. Prefix '1': 1 way. "
            "Index 1, digit '2': single ok (+1), pair '12' in 10-26 (+1) -> 2 ways ('1,2' and '12'). "
            "Index 2, digit '0': single invalid; pair '20' valid -> 1 way ('1,20' from the empty-after-'1' branch; "
            "'12,0' dies). "
            "Index 3, digit '3': single ok (+1); pair '03' invalid. Return 1, the split 1 | 20 | 3. "
            "If the string had been '130', the last step would see single '0' invalid and pair '30' invalid, so 0 ways."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Leading zero: whole answer is 0",
            "'10' and '20' are 1 way each; '30' is 0",
            "'27' is only 1 way (2,7) because 27 is not a letter",
            "A zero after a 1 or 2 is fine; a zero after 3-9 kills the prefix",
        ],
        "mistakes": [
            "Accepting '06' as 6, or treating any two-digit value <= 26 including 00-09",
            "Using 1 <= two <= 26 instead of 10 <= two, which counts leading-zero pairs",
            "Forgetting dp[0]=1, which undercounts two-digit takes at the start",
        ],
        "takeaway": "Decode ways: dp[i] = (single 1-9) * dp[i-1] + (pair 10-26) * dp[i-2], and zeros only live inside 10 or 20.",
        "alternatives": "Full dp array of size n+1 is the same recurrence. DFS + memo on the remaining index is the recursive twin.",
    },
    233: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        inf = amount + 1
        dp = [inf] * (amount + 1)
        dp[0] = 0
        for total in range(1, amount + 1):
            for coin in coins:
                if coin <= total:
                    dp[total] = min(dp[total], dp[total - coin] + 1)
        return dp[amount] if dp[amount] != inf else -1
""",
        "plain": (
            "You have an unlimited supply of each coin value. Make amount exactly, using as few coins as possible. "
            "If no combination sums to amount, return -1."
        ),
        "pattern": (
            "Unbounded knapsack for a minimum, not a count. The capacity is the remaining amount; each coin may "
            "be used any times. Interview flags: initialize the unreachable cells to a sentinel larger than any "
            "real answer (amount+1), and set dp[0] = 0 so the empty combination seeds the rest."
        ),
        "brute": (
            "Recurse on the remaining amount, trying every coin and taking min(1 + recurse(remaining - coin)). "
            "Without memo this is exponential in the number of coins used. You can also DFS with a greedy sort; "
            "greedy is wrong for this problem (coins 1, 3, 4 and amount 6 wants two 3s, not 4+1+1)."
        ),
        "brute_complexity": ("O(n^{amount/min(coin)})", "O(amount)"),
        "optimal": (
            "State: dp[x] = fewest coins that sum to exactly x, or inf if x is impossible. "
            "Transition: dp[x] = min over coins c <= x of (dp[x-c] + 1). Each coin is an unbounded item: using c "
            "once reduces the sub-amount, and that sub-amount may use c again. "
            "Base: dp[0] = 0; dp[1..amount] start at inf = amount+1 (more coins than any feasible answer, since "
            "even all-ones would use only 'amount' coins). "
            "Traversal: amounts from 1 to amount (so x-c is already settled), and for each amount try every coin. "
            "Coin-outer vs amount-outer both work for a min; the amount-outer loop is the usual write-up. "
            "Space: the 1D array of size amount+1 is already optimal; you cannot drop it to O(1) because every "
            "smaller remainder can be a predecessor."
        ),
        "why": (
            "Optimal substructure: a cheapest combination for x has some last coin c, and the rest is a cheapest "
            "combination for x-c. Trying every c finds the best last coin. The inf sentinel stays in a cell "
            "that no coin can complete, and comparing against inf then mapping inf to -1 at the end is how "
            "impossibility is reported. Starting at 0, not inf, is mandatory: zero coins make amount 0."
        ),
        "walkthrough": (
            "coins = [3, 5], amount = 11, inf = 12. "
            "dp[0]=0; 1 and 2 stay 12. "
            "dp[3]=1, dp[4]=12, dp[5]=1, dp[6]=2 (3+3), dp[7]=12, dp[8]=2 (3+5), dp[9]=3 (3+3+3), "
            "dp[10]=2 (5+5), dp[11]=min(dp[8]+1, dp[6]+1)=3. Return 3 (5+3+3). "
            "If amount were 7, dp[7] would still be 12, so return -1."
        ),
        "complexity": ("O(n * amount)", "O(amount)"),
        "edges": [
            "amount = 0 returns 0",
            "No coin divides a remainder, answer -1",
            "A coin larger than amount is simply skipped",
            "One coin equal to amount returns 1",
        ],
        "mistakes": [
            "Initializing dp with 0 instead of inf, so min never updates off the zeros",
            "Returning 0 when the amount is impossible because leftover inf was never mapped to -1",
            "Using a 0/1 inner loop that treats each coin as usable only once",
            "Greedy 'always take the largest coin' which fails on many denominations",
        ],
        "takeaway": "Coin change (min coins) is unbounded knapsack: dp[0]=0, everything else inf, dp[x]=min(dp[x-c]+1).",
        "alternatives": (
            "BFS from 0 adding one coin per layer finds the same minimum depth and can be faster when the answer "
            "is a small number of coins. DFS + memo on remaining amount is the recursive form of the same DP."
        ),
    },
    234: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        total = 0
        run = 0
        for i in range(2, len(nums)):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                run += 1
                total += run
            else:
                run = 0
        return total
""",
        "plain": (
            "An arithmetic slice is a contiguous subarray of length at least 3 whose consecutive differences "
            "are all equal. Count how many such subarrays the array contains."
        ),
        "pattern": (
            "Run-length DP on equal adjacent differences. Once a difference repeats, every new element extends "
            "every still-open arithmetic slice ending at i-1 and also opens one new slice of length 3."
        ),
        "brute": (
            "For every pair (i, j) with j-i+1 >= 3, scan the range and test a constant difference. O(n^2) ranges "
            "times O(n) scans, or O(n^2) if you grow j from i while the difference holds."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "State: run = number of arithmetic slices that end at the current index (also the extra length of "
            "the current equal-diff streak beyond 2). "
            "Transition: if nums[i] - nums[i-1] equals nums[i-1] - nums[i-2], then run += 1 and those 'run' "
            "slices all end at i; add run to the answer. Else the streak dies and run = 0. "
            "Base: run = 0 before index 2; slices need three elements. "
            "Traversal: i from 2 to n-1, left to right. "
            "Space: two integers (run and total)."
        ),
        "why": (
            "Suppose the last k+1 elements share one difference, with k >= 2. The new element can close slices "
            "of length 3, 4, ..., k+1 that all end here: exactly k-1 new slices, which is what incrementing "
            "the previous ending-count by 1 produces. A changed difference cannot extend any of those slices, "
            "so the ending-count resets rather than carrying over."
        ),
        "walkthrough": (
            "nums = [4, 6, 8, 10, 11, 12]. "
            "i=2 (8): diffs 2==2, run=1, total=1  -> [4,6,8]. "
            "i=3 (10): 2==2, run=2, total=3 -> add [6,8,10] and [4,6,8,10]. "
            "i=4 (11): 1!=2, run=0. "
            "i=5 (12): 1==1, run=1, total=4 -> [10,11,12]. Return 4."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Length < 3 returns 0",
            "Strictly arithmetic whole array: count is (n-1)(n-2)/2",
            "Negative differences and zeros (a constant array is arithmetic)",
        ],
        "mistakes": [
            "Requiring length > 3, or counting only maximal slices",
            "Resetting run to 1 instead of 0 on a break (the new pair is only length 2)",
            "Comparing to a global first difference instead of the local pair (i-1, i-2)",
        ],
        "takeaway": "Arithmetic slices: a matching difference adds one more ending-at-i slice than yesterday, and a break resets the run.",
        "alternatives": "Explicit dp[i] = dp[i-1]+1 on a matching difference, 0 otherwise, then sum(dp). Same O(n) with an array.",
    },
    235: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        max_len = max(len(word) for word in words)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True
        for i in range(1, n + 1):
            start = max(0, i - max_len)
            for j in range(start, i):
                if dp[j] and s[j:i] in words:
                    dp[i] = True
                    break
        return dp[n]
""",
        "plain": (
            "Decide whether s can be written as a concatenation of dictionary words. Words may be reused, "
            "order is fixed by s, and you may not rearrange letters. Return true if at least one segmentation exists."
        ),
        "pattern": (
            "Prefix boolean DP / unbounded word knapsack on a string. dp[i] asks whether the prefix of length i "
            "is a sequence of dictionary words. A set lookup plus a max-word-length cap keeps the inner scan cheap."
        ),
        "brute": (
            "From the current index try every dictionary word as a prefix match and recurse. Exponential overlap. "
            "Without a set, scanning the dict at every index is an extra O(|dict|) factor that TLE's on long strings."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i] is True iff s[:i] can be segmented. "
            "Transition: dp[i] is True if some j < i has dp[j] True and s[j:i] is in the dictionary. "
            "Cap j at i - max_len so you never test a slice longer than every word. "
            "Base: dp[0] = True, the empty prefix is segmented vacuously. "
            "Traversal: i from 1 to n, and for each i scan j from i-max_len to i-1. Break early on the first hit. "
            "Space: boolean array of n+1; you need arbitrary earlier True prefixes, so this does not roll down to O(1)."
        ),
        "why": (
            "If a prefix is segmentable, there is a last dictionary word ending at i. That word starts at some j, "
            "and s[:j] must itself be segmentable. Trying every plausible j finds that last word if it exists. "
            "dp[0]=True is the seed that lets the first word attach at the start; without it every dp[i] stays False."
        ),
        "walkthrough": (
            "s = 'redapple', words = {'red', 'apple', 'app'}. max_len=5. "
            "dp[0]=True. "
            "i=3: s[0:3]='red' in dict, dp[3]=True. "
            "i=6: s[3:6]='app' in dict and dp[3], dp[6]=True. "
            "i=8: s[3:8]='apple' in dict and dp[3], dp[8]=True (also s[6:8]='le' is not a word, but we already succeeded). "
            "Return True. If the dict lacked 'apple' and 'le', dp[8] would stay False."
        ),
        "complexity": ("O(n * L * min(n, M))", "O(n + W)"),
        "edges": [
            "A word equal to the whole string",
            "Dictionary words that overlap ('app' and 'apple') so early True prefixes must not block later ones",
            "Characters in s that never appear in any word: dp stays False from there on",
        ],
        "mistakes": [
            "Using a list for membership tests instead of a set",
            "Forgetting dp[0]=True",
            "Allowing overlapping reuse that consumes characters twice (the prefix split already prevents this if you only use s[j:i])",
            "Skipping the max-length bound and TLE'ing on n=300 with long inner loops",
        ],
        "takeaway": "Word break: dp[i] is True if some True prefix dp[j] plus a dictionary slice s[j:i] reaches i.",
        "alternatives": (
            "DFS + memo on the start index, or a trie of the dictionary so you walk characters instead of slicing. "
            "Same O(n^2) family; the boolean prefix array is the usual interview write-up."
        ),
    },
    236: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails: List[int] = []
        for value in nums:
            lo, hi = 0, len(tails)
            while lo < hi:
                mid = (lo + hi) // 2
                if tails[mid] < value:
                    lo = mid + 1
                else:
                    hi = mid
            if lo == len(tails):
                tails.append(value)
            else:
                tails[lo] = value
        return len(tails)
""",
        "plain": (
            "A subsequence keeps relative order but may drop elements. Return the length of the longest "
            "subsequence whose values are strictly increasing. The subsequence need not be contiguous."
        ),
        "pattern": (
            "Two stacked answers live here. The textbook DP is O(n^2): longest increasing subsequence ending at i. "
            "The interview-impress version maintains tails, where tails[len] is the smallest tail of all increasing "
            "subsequences of that length, and binary-searches each new value into that nondecreasing array in O(n log n)."
        ),
        "brute": (
            "Standard DP, which you should still be able to write on a whiteboard. "
            "State: dp[i] = length of the LIS that ends at index i. "
            "Transition: dp[i] = 1 + max(dp[j] for j < i if nums[j] < nums[i]), or 1 if no such j. "
            "Base: every dp[i] starts at 1 (the element alone). "
            "Traversal: i from 0 to n-1, inner j from 0 to i-1. "
            "Answer: max(dp). Time O(n^2), space O(n). Recursing over all 2^n subsequences is the true brute and is useless."
        ),
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": (
            "Maintain tails as an increasing array where tails[k] is the smallest tail value among all increasing "
            "subsequences of length k+1 seen so far. "
            "For each value, binary-search the first position lo where tails[lo] >= value (strict LIS, so equal "
            "values replace rather than extend). If lo == len(tails), the value is larger than every tail and "
            "extends the longest subsequence by one. Otherwise replace tails[lo] with value, which shortens that "
            "length's tail and makes future extensions easier. "
            "Base: tails starts empty. "
            "Traversal: left to right through nums; the search is on tails, which stays sorted. "
            "Space: O(n) for tails in the worst case (already strictly increasing input). "
            "The length of tails is the LIS length; tails is not itself one LIS (replacements scramble the actual sequence)."
        ),
        "why": (
            "Among all increasing subsequences of a given length, the one with the smallest tail is the most "
            "extensible: any later value that could follow a larger tail can also follow this smaller one. "
            "Replacing tails[lo] never decreases any length we have already achieved, and it can only help later "
            "values attach. Appending when value is a new maximum length is the only way the answer grows. "
            "The search uses tails[mid] < value so an equal value lands on that slot and we do not claim a strict increase."
        ),
        "walkthrough": (
            "nums = [3, 1, 5, 2, 6, 4, 7]. "
            "3 -> tails=[3]. "
            "1 replaces 3 -> [1]. "
            "5 appends -> [1, 5]. "
            "2 replaces 5 -> [1, 2]. "
            "6 appends -> [1, 2, 6]. "
            "4 replaces 6 -> [1, 2, 4]. "
            "7 appends -> [1, 2, 4, 7]. Length 4. "
            "One realizing LIS is 1,2,4,7; another is 1,2,6,7. The O(n^2) table would set "
            "dp=[1,1,2,2,3,3,4] with the same max."
        ),
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "Strictly decreasing array: LIS length 1, tails keeps replacing index 0",
            "Strictly increasing array: tails is a copy of nums",
            "Duplicates: they do not extend a strict LIS",
            "A single element",
        ],
        "mistakes": [
            "Using <= in the binary search, which builds a non-decreasing subsequence instead of a strict one",
            "Returning tails itself as the subsequence; only its length is guaranteed",
            "Writing the O(n^2) DP with nums[j] <= nums[i] when the problem is strict",
            "Binary-searching the original array instead of tails",
        ],
        "takeaway": "LIS: know O(n^2) dp[i]=1+max(dp[j] for j<i if nums[j]<nums[i]), then tails + binary search for O(n log n).",
        "alternatives": (
            "O(n^2) DP is the version to write if the follow-up has not been asked, and it generalizes to "
            "counting LIS (next problem) which tails cannot do. Fenwick/segment tree on compressed values also "
            "gets O(n log n) and can carry counts."
        ),
    },
    237: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        reachable = [False] * (target + 1)
        reachable[0] = True
        for value in nums:
            for amount in range(target, value - 1, -1):
                if reachable[amount - value]:
                    reachable[amount] = True
            if reachable[target]:
                return True
        return reachable[target]
""",
        "plain": (
            "Split the array into two subsets with equal sums. Every element must go in one subset or the other, "
            "and the subsets must be disjoint and cover the array. Return whether such a split exists."
        ),
        "pattern": (
            "0/1 knapsack subset-sum. Equal partition is possible only when the total is even, and then only when "
            "some subset sums to total/2. Each number may be used at most once, so the inner amount loop walks backward."
        ),
        "brute": (
            "Try all 2^n assignments of items to left or right and compare sums. Meet-in-the-middle on two halves "
            "is O(2^{n/2}) and still heavier than DP for the usual n<=200, sum<=2e4 constraints."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "If total is odd, return False. Target = total/2. "
            "State: reachable[t] is True iff some subset of the numbers processed so far sums to t. "
            "Transition: for each value, for amount from target down to value, reachable[amount] becomes True "
            "if reachable[amount - value] was already True. Walking downward makes sure each value is used at most "
            "once (the amount-value lookup still holds yesterday's set). "
            "Base: reachable[0] = True. "
            "Traversal: items outer, amounts inner backward. "
            "Space: one boolean array of size target+1; a 2D table of items vs amounts is the uncompressed form. "
            "Early exit when reachable[target] flips True."
        ),
        "why": (
            "A partition exists exactly when a subset sums to half the total, because the complement automatically "
            "gets the other half. The 0/1 update is the subset-sum recurrence: take the number (need amount-value "
            "already possible without it) or skip it (amount already possible). Backward iteration is the standard "
            "trick that reuses one array without resurrecting the same item in the same pass."
        ),
        "walkthrough": (
            "nums = [3, 1, 4, 2, 2], total=12, target=6. "
            "Start reachable = {0}. "
            "3: {0, 3}. "
            "1: {0, 3, 1, 4}. "
            "4: {0, 3, 1, 4, 7, 8, 5, 8} clipped to 6 -> {0,1,3,4,5}. 4+2 not yet. "
            "2: 6-2=4 is True, so 6 becomes True. Return True (e.g. {2,4} and {3,1,2})."
        ),
        "complexity": ("O(n * sum(nums))", "O(sum(nums))"),
        "edges": [
            "Odd total: immediately False",
            "A single element equal to the rest combined (target equals that element)",
            "All zeros: total 0, target 0, reachable[0] is True",
            "One number larger than target: it can never be in a half, and the inner loop just skips it",
        ],
        "mistakes": [
            "Iterating amounts upward, which turns the 0/1 knapsack into unbounded (the same number is reused)",
            "Forgetting the odd-sum cutoff",
            "Using a set of reachable sums without capping at target, which wastes time on huge sums",
        ],
        "takeaway": "Equal partition is subset-sum to total/2: 0/1 knapsack, backward inner loop, reachable[0]=True.",
        "alternatives": "Bitset shift (reachable |= reachable << value) is the same DP packed into bits; handy in Python, rarer on a whiteboard.",
    },
    238: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [n] * n
        for total in range(1, n + 1):
            k = 1
            while k * k <= total:
                square = k * k
                dp[total] = min(dp[total], dp[total - square] + 1)
                k += 1
        return dp[n]
""",
        "plain": (
            "Write n as a sum of perfect squares (1, 4, 9, ...), repeating squares allowed. Return the smallest "
            "number of squares in such a sum."
        ),
        "pattern": (
            "Unbounded knapsack with item sizes 1^2, 2^2, ... floor(sqrt(n))^2, minimizing the number of items. "
            "Same skeleton as coin change: dp[0]=0, other cells start high, add one square at a time."
        ),
        "brute": (
            "Recurse on remaining n, subtracting every square <= remaining. Exponential without memo. "
            "Trying all unordered partitions is even worse."
        ),
        "brute_complexity": ("O(n^{sqrt(n)})", "O(sqrt(n))"),
        "optimal": (
            "State: dp[x] = fewest squares that sum to x. "
            "Transition: dp[x] = min over k with k*k <= x of dp[x - k*k] + 1. "
            "Base: dp[0] = 0; initialize dp[1..n] to n, a safe upper bound (n ones). "
            "Traversal: x from 1 to n, and for each x try k = 1, 2, ... while k*k <= x. "
            "Space: O(n); every smaller remainder can be a predecessor, so the array does not collapse to a few variables."
        ),
        "why": (
            "Any optimal sum for x has a last square k^2, and the prefix x-k^2 must itself be optimal. Trying every "
            "k covers the last term. Squares may repeat because the subproblem is allowed to pick the same k again, "
            "which is the unbounded-knapsack reading."
        ),
        "walkthrough": (
            "n = 13. Squares 1, 4, 9. "
            "dp[1]=1, dp[2]=2, dp[3]=3, dp[4]=1, dp[5]=2, ... "
            "dp[8]=2 (4+4), dp[9]=1, dp[12]=3 (4+4+4), dp[13]=min(dp[12]+1, dp[9]+1, dp[4]+1)=2. "
            "Return 2 because 4+9."
        ),
        "complexity": ("O(n * sqrt(n))", "O(n)"),
        "edges": [
            "n is itself a square: answer 1",
            "n = 2: 1+1, answer 2",
            "n = 7: 4+1+1+1, answer 4 (Lagrange's 4^k(8m+7) case)",
        ],
        "mistakes": [
            "Using each square at most once (0/1) so 8 cannot be 4+4",
            "Starting dp at 0 instead of a large bound",
            "Looping k*k < n instead of <= n and missing n itself being a square",
        ],
        "takeaway": "Perfect squares is coin change with coins 1,4,9,...: unbounded min, dp[0]=0.",
        "alternatives": (
            "BFS from n, subtracting squares, first time you hit 0 is the answer (often faster). "
            "Number theory: Lagrange says at most 4 squares; a number is 4 iff it is 4^k(8m+7), 1 iff square, "
            "2 iff a sum of two squares, else 3. Elegant, easier to get wrong under pressure than the DP."
        ),
    },
    239: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        dp = [0] * (target + 1)
        dp[0] = 1
        for total in range(1, target + 1):
            for value in nums:
                if value <= total:
                    dp[total] += dp[total - value]
        return dp[target]
""",
        "plain": (
            "Count ordered sequences of numbers from nums that sum to target. Order matters: (1,3) and (3,1) "
            "are two different sequences. Numbers may be reused freely."
        ),
        "pattern": (
            "Unbounded knapsack that counts permutations, not combinations. The giveaway is 'order matters'. "
            "Loop amounts in the outer loop and numbers in the inner loop so that different last elements "
            "create different sequences."
        ),
        "brute": (
            "Recurse on remaining target, trying every number as the next term. Memo on remaining amount turns "
            "this into the same DP. Generating combinations and then multiplying by permutations of duplicates "
            "is messier than counting permutations directly."
        ),
        "brute_complexity": ("O(n^{target/min(nums)})", "O(target)"),
        "optimal": (
            "State: dp[x] = number of ordered sequences that sum to x. "
            "Transition: dp[x] += dp[x - value] for every value <= x. Reading this as 'sequences of sum x that "
            "end with value'. "
            "Base: dp[0] = 1, one empty sequence. "
            "Traversal: for total from 1 to target, for each value in nums. Amount-outer is mandatory for "
            "permutations. (If you swapped the loops you would count combinations, like coin-change-2.) "
            "Space: O(target). The array cannot shrink because every smaller sum is a prefix of some sequence."
        ),
        "why": (
            "Every non-empty sequence has a last value. Summing dp[x-value] over choices of that last value "
            "counts each sequence once. dp[0]=1 seeds the one-element sequences. Because the inner loop runs "
            "for every total, a sequence is built left-to-right in any order of values, which is why (1,3) and "
            "(3,1) both appear."
        ),
        "walkthrough": (
            "nums = [1, 3], target = 4. dp[0]=1. "
            "dp[1]=dp[0]=1 -> [1]. "
            "dp[2]=dp[1]=1 -> [1,1]. "
            "dp[3]=dp[2]+dp[0]=2 -> [1,1,1] and [3]. "
            "dp[4]=dp[3]+dp[1]=3 -> [1,1,1,1], [1,3], [3,1]. Return 3. "
            "[3,1] and [1,3] are both present; [1,1,3] would overshoot 4 so it is not a fourth way."
        ),
        "complexity": ("O(n * target)", "O(target)"),
        "edges": [
            "target = 0 is 1 (empty sequence); constraints usually start at 1, but dp[0]=1 is still the seed",
            "A number larger than target is skipped",
            "nums containing 1 makes every target reachable",
        ],
        "mistakes": [
            "Swapping the loops and counting combinations instead of permutations",
            "Forgetting dp[0]=1, which zeros the entire array",
            "Deduplicating sequences as sets, which contradicts 'order matters'",
        ],
        "takeaway": "Combination Sum IV is permutation-complete unbounded DP: amount outer, nums inner, dp[0]=1.",
        "alternatives": "Top-down memo on remaining target with a loop over nums as the next choice. Same counts.",
    },
    240: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        max_val = max(nums)
        points = [0] * (max_val + 1)
        for value in nums:
            points[value] += value
        prev2, prev1 = 0, 0
        for earn in points:
            prev2, prev1 = prev1, max(prev1, prev2 + earn)
        return prev1
""",
        "plain": (
            "You may pick a number v, score v, and then every copy of v is taken, but every copy of v-1 and v+1 "
            "is deleted and cannot be scored. Repeat until the array is empty. Maximize the total score."
        ),
        "pattern": (
            "Reduce to house robber. Bucket the total points of each value, then values become houses on a line: "
            "taking value v forbids taking v-1, which is exactly the adjacent-house constraint."
        ),
        "brute": (
            "At each step choose a remaining value, add points, delete neighbors, recurse. Exponential in the "
            "number of distinct values, with overlapping subproblems on the remaining set."
        ),
        "brute_complexity": ("O(2^d)", "O(d)"),
        "optimal": (
            "Build points[v] = v * (count of v). Missing values stay 0, which the robber will skip for free. "
            "State: same as house robber on the points array, dp[v] = max score using values <= v. "
            "Transition: skip v (dp[v-1]) or take all copies of v (dp[v-2] + points[v]). "
            "Base: dp before 0 is 0. "
            "Traversal: v from 0 to max(nums), left to right. "
            "Space: two rollers on top of the O(max_val) points table."
        ),
        "why": (
            "If you ever take one copy of v you might as well take every copy: they all score, and the neighbor "
            "penalty is the same. After collapsing copies, the only remaining conflict is between neighboring "
            "integers, so the house-robber recurrence is exact. Zero buckets for missing integers keep the "
            "index alignment with the numeric line."
        ),
        "walkthrough": (
            "nums = [2, 2, 3, 3, 3, 4]. points[2]=4, points[3]=9, points[4]=4. "
            "Rob [0, 0, 4, 9, 4]: "
            "0, 0, 4, max(4, 0+9)=9, max(9, 4+4)=9. Return 9 (take the three 3s, delete 2s and 4s). "
            "Taking 2s and 4s instead is 8."
        ),
        "complexity": ("O(n + max(nums))", "O(max(nums))"),
        "edges": [
            "All numbers equal: take them all (no neighbor exists)",
            "A pair of adjacent values only: take the side with more total points",
            "Sparse large max with few elements: the points array is still sized by max, which is fine under typical limits",
        ],
        "mistakes": [
            "Storing counts instead of value*count, then forgetting to multiply back when taking",
            "Sorting unique values and skipping the numeric gap (2 then 5 are not adjacent houses)",
            "Not collapsing duplicates, so two 3s look like adjacent houses of equal value",
        ],
        "takeaway": "Delete and earn: bucket points by value, then house-robber along the number line.",
        "alternatives": (
            "If max(nums) is huge, walk sorted unique keys and apply the same take/skip using the previous key "
            "only when it equals current-1; otherwise taking both is legal. O(n log n) from the sort."
        ),
    },
    241: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def integerBreak(self, n: int) -> int:
        dp = [0] * (n + 1)
        for total in range(2, n + 1):
            for left in range(1, total):
                right = total - left
                dp[total] = max(dp[total], left * right, left * dp[right])
        return dp[n]
""",
        "plain": (
            "Split the integer n into at least two positive integers that sum to n. Maximize the product of "
            "those parts. Order does not matter; 2+3 and 3+2 are the same break."
        ),
        "pattern": (
            "Unbounded break DP on a single integer. For each total, try the first cut, and let the right piece "
            "either stay whole or be further broken (already stored in dp[right]). A famous math shortcut is "
            "'break into 3s, avoid leftover 1s'."
        ),
        "brute": (
            "Recurse on every split point, multiplying the left integer by the best product of the right. "
            "Without memo the split tree is exponential."
        ),
        "brute_complexity": ("O(n * 2^n)", "O(n)"),
        "optimal": (
            "State: dp[t] = maximum product from breaking t into at least two parts. "
            "Transition: for left in 1..t-1, right = t-left, dp[t] = max(left * right, left * dp[right]). "
            "left * right covers a single cut with both sides uncut; left * dp[right] covers further cuts of the right. "
            "(dp[right] is 0 for right=1, so that branch contributes nothing extra.) "
            "Base: dp[0]=dp[1]=0; the loop starts at 2, and 2 can only become 1*1=1. "
            "Traversal: increasing t so every smaller right is already solved. "
            "Space: O(n) array; two variables cannot store every smaller right."
        ),
        "why": (
            "An optimal break of t has a first part left and a remainder right. The remainder is either a single "
            "part or an optimal break of right, and we take the better. Trying every left finds the first cut. "
            "Requiring a cut at the top level (the left loop always splits t) enforces 'at least two parts' even "
            "when a smaller integer's dp stored a forced split of that smaller integer."
        ),
        "walkthrough": (
            "n = 8. "
            "dp[2]=1, dp[3]=2, dp[4]=4 (2*2), dp[5]=6 (2*3), dp[6]=9 (3*3), dp[7]=12 (3*4), dp[8]=18 (3*3*2 via left=2 and dp[6]=9, or left=3 and dp[5]=6). "
            "Return 18."
        ),
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "n = 2 returns 1 (only 1+1)",
            "n = 3 returns 2 (1+2, not 1+1+1)",
        ],
        "mistakes": [
            "Allowing dp[n] = n itself, which skips the required split of the original integer",
            "Only comparing left * right and missing further breaks",
            "Starting the loop at 1, where there is no legal break",
        ],
        "takeaway": "Integer break DP: dp[t] = max over cuts of left * max(right, dp[right]), and n itself must be split.",
        "alternatives": (
            "Math: parts of 4 should become 2+2; parts of 1 never; prefer 3s; if n % 3 == 1 use two 2s plus 3s "
            "(because 3+1=4 is worse than 2+2). Product is 3^{k} or 3^{k}*2 or 3^{k}*4. O(1) after the observation. "
            "Mention it; the DP is the one that shows you can derive the answer without the theorem."
        ),
    },
    242: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        lengths = [1] * n
        counts = [1] * n
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    candidate = lengths[j] + 1
                    if candidate > lengths[i]:
                        lengths[i] = candidate
                        counts[i] = counts[j]
                    elif candidate == lengths[i]:
                        counts[i] += counts[j]
        longest = max(lengths)
        return sum(
            count for length, count in zip(lengths, counts) if length == longest
        )
""",
        "plain": (
            "Count how many longest strictly increasing subsequences exist. Two subsequences are different if "
            "they use different index sequences, even when the values look the same."
        ),
        "pattern": (
            "O(n^2) LIS DP with a second array that piggybacks counts. tails binary search can give the length "
            "but not the number of ways, so this problem stays with the quadratic pair of arrays."
        ),
        "brute": (
            "Enumerate all increasing subsequences and count those of maximum length. Exponential."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: lengths[i] = LIS length ending at i; counts[i] = how many subsequences of that length end at i. "
            "Transition: for each j < i with nums[j] < nums[i], let candidate = lengths[j]+1. "
            "If candidate > lengths[i], i has a new longer ending, so lengths[i]=candidate and counts[i]=counts[j]. "
            "If candidate == lengths[i], those extra ways also end at i, so counts[i] += counts[j]. "
            "Base: both arrays start at 1 (the singleton at i). "
            "Traversal: i left to right, j over the prefix. "
            "Answer: sum of counts[i] where lengths[i] equals max(lengths). "
            "Space: two O(n) arrays; no useful rolling compression because every earlier j is a potential parent."
        ),
        "why": (
            "The LIS ending at i is formed by appending nums[i] to an LIS ending at a smaller previous value. "
            "If several previous endings share the best predecessor length, their way-counts add because they "
            "are disjoint families of index sequences. Taking max length separately from summing counts is what "
            "stops shorter subsequences from polluting the answer."
        ),
        "walkthrough": (
            "nums = [1, 2, 4, 3, 5]. "
            "i=0: L=1 C=1. "
            "i=1 (2): from 1, L=2 C=1. "
            "i=2 (4): from 2, L=3 C=1. "
            "i=3 (3): from 2, L=3 C=1. "
            "i=4 (5): from 4, candidate 4 with C=1; from 3, candidate 4 with C=1; counts[4]=2, lengths[4]=4. "
            "Longest is 4, total ways 2 (1,2,4,5 and 1,2,3,5)."
        ),
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "All equal: each index is an LIS of length 1, answer n",
            "Strictly increasing: exactly one LIS, the whole array",
            "Several disjoint increasing runs of the same length: add their counts",
        ],
        "mistakes": [
            "Resetting counts[i] on an equal candidate instead of adding",
            "Returning max(counts) instead of summing counts at the maximum length",
            "Allowing non-strict increases",
        ],
        "takeaway": "Number of LIS needs two arrays: lengths for the best ending length, counts for how many ways to reach it.",
        "alternatives": (
            "Fenwick tree of (max length, count) on compressed values in O(n log n). Do not use the tails array "
            "from length-only LIS; replacements destroy the way-count."
        ),
    },
    243: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total = 0
        max_ending = 0
        min_ending = 0
        best_max = nums[0]
        best_min = nums[0]
        for value in nums:
            total += value
            max_ending = max(value, max_ending + value)
            min_ending = min(value, min_ending + value)
            best_max = max(best_max, max_ending)
            best_min = min(best_min, min_ending)
        if best_max < 0:
            return best_max
        return max(best_max, total - best_min)
""",
        "plain": (
            "The array is circular: the tail may join the head as one contiguous block. Return the maximum sum "
            "of any non-empty contiguous block, possibly wrapping around the join."
        ),
        "pattern": (
            "Kadane twice. A non-wrapping answer is ordinary max-subarray. A wrapping answer is total minus the "
            "minimum (non-wrapping) subarray, because the wrap is the complement of a middle gap. If every value "
            "is negative, the wrap formula would invent an empty selection, so fall back to ordinary Kadane."
        ),
        "brute": (
            "For each start, walk n elements around the circle and keep a running sum, tracking the max. O(n^2). "
            "Doubling the array and running Kadane with a length cap is also O(n) extra space and easy to get wrong."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "State: max_ending / min_ending are the best max and min subarray sums ending at the current index "
            "(standard Kadane states). best_max and best_min are global. total is the sum of the whole array. "
            "Transition: max_ending = max(value, max_ending + value); min_ending analogously with min. "
            "Base: both ending sums start at 0 so the first value becomes value; best_* start at nums[0] to cover n=1. "
            "Traversal: a single left-to-right pass. "
            "Answer: max(best_max, total - best_min), except when best_max < 0 (all negative), return best_max. "
            "Space: O(1)."
        ),
        "why": (
            "Every circular subarray is either a linear interval or the union of a prefix and a suffix. The latter "
            "is total minus the excluded middle, and the excluded middle that maximizes the wrap is the minimum "
            "linear subarray. Kadane's min and max recurrences find those two linear extremes in one pass. "
            "When the whole array is negative, the minimum subarray is the whole array, total - best_min = 0, "
            "which would be an empty wrap; the problem requires non-empty, so the largest (least negative) element "
            "from ordinary max Kadane is the answer."
        ),
        "walkthrough": (
            "nums = [5, -3, 5]. total=7. "
            "Kadane max: 5, then 5-3=2, then 2+5=7, best_max=7. "
            "Kadane min: 5, then -3, then -3+5=2, best_min=-3. "
            "Wrap = 7 - (-3) = 10, which is the two 5s joined around the circle. Return max(7, 10)=10. "
            "On [-2, -5, -1], best_max=-1 < 0, return -1, not 0."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "All negative: return the largest element",
            "All positive: return the total (wrap and non-wrap agree)",
            "Single element",
            "Wrap that uses both ends and skips a deep negative hole in the middle",
        ],
        "mistakes": [
            "Returning total - minKadane even when that is 0 and every element is negative",
            "Allowing an empty subarray as max Kadane's default 0 on all-negative input",
            "Forgetting the array is circular and only running ordinary Kadane",
        ],
        "takeaway": "Circular max subarray is max(Kadane, total - minKadane), and all-negative input is just Kadane.",
        "alternatives": "Prefix and suffix maxes: best prefix[i] + best suffix[i+1]. Same O(n), more arrays.",
    },
    244: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def mostPoints(self, questions: List[List[int]]) -> int:
        n = len(questions)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            points, brainpower = questions[i]
            nxt = min(n, i + brainpower + 1)
            take = points + dp[nxt]
            skip = dp[i + 1]
            dp[i] = max(take, skip)
        return dp[0]
""",
        "plain": (
            "A list of questions, each worth points and imposing a brainpower cooldown: if you solve question i, "
            "you must skip the next brainpower questions. You may skip without a cooldown. Maximize points from "
            "the sequence, processing in order (you never go back)."
        ),
        "pattern": (
            "Right-to-left 1D DP. The future after a jump is already known if you fill from the end, so a take "
            "can add dp[i + brainpower + 1] in O(1)."
        ),
        "brute": (
            "From index i, recurse on skip (i+1) or take (i+brainpower+1). Memo on i is the recursive twin of the "
            "array below. Without memo the branching is exponential."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i] = maximum points available from questions[i..n-1]. dp[n] = 0 (no questions left). "
            "Transition: skip = dp[i+1]; take = points[i] + dp[min(n, i+brainpower+1)]. dp[i] = max(take, skip). "
            "Base: dp[n] = 0. "
            "Traversal: i from n-1 down to 0, so both the next index and the jump target are already filled. "
            "Space: O(n). You could roll only if you stored every future cell; you still need random access to "
            "the jump, so a full array is the honest layout."
        ),
        "why": (
            "At i the only decisions are take or skip, and they land on strictly later indices. Those later "
            "indices already hold the optimal tails, so the recurrence has no hidden choice. Filling backward "
            "is required because a forward fill would read jump targets that are still zero."
        ),
        "walkthrough": (
            "questions = [[4, 2], [2, 1], [6, 1], [8, 0], [3, 1]]. "
            "i=4 [3,1]: take 3, skip 0 -> 3. "
            "i=3 [8,0]: take 8+dp[4]=11, skip 3 -> 11. "
            "i=2 [6,1]: take 6+dp[4]=9, skip 11 -> 11. "
            "i=1 [2,1]: take 2+dp[3]=13, skip 11 -> 13. "
            "i=0 [4,2]: take 4+dp[3]=15, skip 13 -> 15. "
            "Return 15 (solve 0, then 3, then 4: 4+8+3)."
        ),
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Last question: take it, there is nothing to skip into",
            "brainpower large enough to jump past the end: take is just that question's points",
            "Always-better to skip a low-point question that blocks a huge later one",
        ],
        "mistakes": [
            "Filling left to right and reading uncomputed jump targets",
            "Jumping i+brainpower instead of i+brainpower+1 (off-by-one on how many to skip)",
            "Forgetting you may skip even when taking looks locally greedy",
        ],
        "takeaway": "Brainpower questions: dp from the back, take = points + dp[i+brain+1], skip = dp[i+1].",
        "alternatives": "Top-down memo on the start index is the same recurrence and is natural to write first.",
    },
    245: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        travel = set(days)
        last = days[-1]
        dp = [0] * (last + 1)
        for day in range(1, last + 1):
            if day not in travel:
                dp[day] = dp[day - 1]
            else:
                dp[day] = min(
                    dp[max(0, day - 1)] + costs[0],
                    dp[max(0, day - 7)] + costs[1],
                    dp[max(0, day - 30)] + costs[2],
                )
        return dp[last]
""",
        "plain": (
            "You travel on a given list of calendar days. A 1-day, 7-day, or 30-day pass can be bought on a "
            "travel day and covers a window of that length. Minimize the total money spent so every travel day "
            "is covered. Idle days need no ticket."
        ),
        "pattern": (
            "Calendar DP with three ticket durations. On a travel day the last purchase that covers it started "
            "1, 7, or 30 days ago (or today, which is day-1 / day-7 / day-30 relative to the end of the pass). "
            "Non-travel days copy yesterday's cost."
        ),
        "brute": (
            "From the next uncovered travel day, try buying each of the three passes and recurse. Memo on the "
            "index into days. Exponential without memo."
        ),
        "brute_complexity": ("O(3^n)", "O(n)"),
        "optimal": (
            "State: dp[d] = min cost to cover all travel days among 1..d. "
            "Transition: if d is not a travel day, dp[d] = dp[d-1]. Else dp[d] = min(dp[d-1]+costs[0], "
            "dp[d-7]+costs[1], dp[d-30]+costs[2]), clamping the index at 0. Buying a 7-day pass that ends on d "
            "means the prefix through d-7 was already paid. "
            "Base: dp[0] = 0. "
            "Traversal: d from 1 to last travel day. "
            "Space: O(last day). You can store only 30 rolling days because a 30-day pass is the longest lookback."
        ),
        "why": (
            "There is an optimal schedule whose last pass ends on or after the last travel day and starts on some "
            "travel day. Conditioning on that pass's duration lands on a strictly earlier prefix that is already "
            "optimal. Copying through idle days keeps the calendar index aligned without charging for staying home."
        ),
        "walkthrough": (
            "days = [1, 3, 8], costs = [2, 7, 15] (1-day, 7-day, 30-day). "
            "d=1 travel: min(2,7,15)=2. "
            "d=2 idle: 2. "
            "d=3 travel: min(dp[2]+2=4, dp[0]+7=7, 15)=4. "
            "d=4..7 idle: 4. "
            "d=8 travel: min(dp[7]+2=6, dp[1]+7=9, dp[0]+15=15)=6. "
            "Return 6 (three 1-day passes). A 7-day pass on day 1 would cover 1 and 3 but still need day 8, totaling 9."
        ),
        "complexity": ("O(D)", "O(D)"),
        "edges": [
            "One travel day: min of the three pass prices (usually the 1-day)",
            "Travel days packed inside 7 days: a single 7-day pass may beat seven 1-days",
            "days spanning more than 30: a 30-day pass can cover a dense month",
        ],
        "mistakes": [
            "Charging idle days as if they needed a ticket",
            "Using day-7 without max(0, ...) and indexing negative",
            "DP only on travel indices but then subtracting 7 calendar days instead of finding the previous uncovered travel index",
        ],
        "takeaway": "Ticket DP: on a travel day take min of 1/7/30 lookbacks; idle days copy yesterday.",
        "alternatives": (
            "DP over the n travel days: for each i, binary-search the last day not covered by a pass bought at i, "
            "O(n log n). Same idea, indexed by trip number instead of calendar day."
        ),
    },
    246: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hold = -10**18
        sold = 0
        rest = 0
        for price in prices:
            prev_hold, prev_sold, prev_rest = hold, sold, rest
            hold = max(prev_hold, prev_rest - price)
            sold = prev_hold + price
            rest = max(prev_rest, prev_sold)
        return max(sold, rest)
""",
        "plain": (
            "You may buy and sell a stock as many times as you like, but after every sell you must sit out the "
            "next day (cooldown). You hold at most one share. Maximize profit."
        ),
        "pattern": (
            "State machine DP with three labels: hold (have a share), sold (just sold today, cooldown tonight), "
            "rest (flat, allowed to buy tomorrow). Transitions are the legal actions; yesterday's triple must be "
            "snapshotted so a sell cannot buy on the same day."
        ),
        "brute": (
            "DFS on (index, holding, cooldown flag). Exponential without memo. Memo on those three coordinates "
            "is O(n) states and is the recursive form of the machine below."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State after considering a prefix of days: hold, sold, rest as defined above. "
            "Transition on price: hold = max(stay holding, buy from rest: prev_rest - price); "
            "sold = sell today: prev_hold + price; "
            "rest = max(stay resting, enter rest from yesterday's sold). "
            "Base: hold = -inf (cannot hold a share you never bought), sold = 0, rest = 0. "
            "Traversal: left to right, one price at a time, always from the previous day's triple. "
            "Space: O(1) three integers. An array dp[i][3] is the unrolled form. "
            "Answer max(sold, rest); ending in hold means you never sold the last share, which cannot beat selling it."
        ),
        "why": (
            "The cooldown is a one-day delay between a sell and the next buy. Encoding that delay as its own "
            "sold state makes an illegal rest->buy-from-sold-same-day transition impossible: buy only reads rest, "
            "and rest only absorbs sold on the next iteration. Each state stores the best profit of all histories "
            "that currently sit in that label, which is enough by optimal substructure of the machine."
        ),
        "walkthrough": (
            "prices = [2, 6, 1, 7]. Start hold=-inf, sold=0, rest=0. "
            "After 2: hold=max(-inf, 0-2)=-2, sold stays a sentinel (sold a share we never held), rest=0. "
            "After 6: hold=-2, sold=-2+6=4, rest=0. "
            "After 1: hold=max(-2, 0-1)=-1 (rebuy cheaper from rest), sold=-1, rest=max(0, 4)=4 (cooldown after the 4-profit sale). "
            "After 7: hold=-1, sold=-1+7=6, rest=4. "
            "Return max(6, 4)=6 (buy at 1, sell at 7). Buying at 2 and selling at 6 is only 4, and cooldown blocks buying the 1 the next day."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Length 1: profit 0",
            "Strictly decreasing: never buy, profit 0",
            "A dip that is the cooldown day after a sell: you cannot buy that dip",
        ],
        "mistakes": [
            "Reusing today's sold as the source of a same-day buy (no snapshot)",
            "Only two states hold/cash as in stock II, which ignores the cooldown",
            "Returning hold as a candidate answer",
        ],
        "takeaway": "Cooldown stock is a 3-state machine: hold, sold, rest; buy only from rest, and snapshot yesterday.",
        "alternatives": "dp[i][holding] with an extra cooldown boolean, or rest[i] = max(rest[i-1], sold[i-1]). Same O(n).",
    },
    247: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i - 1]:
                profit += prices[i] - prices[i - 1]
        return profit
""",
        "plain": (
            "Unlimited buy/sell of one share at a time, no cooldown, no fee. Maximize profit. You may complete "
            "as many transactions as you want, but you must sell before buying again."
        ),
        "pattern": (
            "Two equivalent views. Greedy: every uphill adjacent difference is a profitable micro-trade, and "
            "chaining them equals one buy at the valley and sell at the peak. DP: two states hold and cash."
        ),
        "brute": (
            "DFS choosing buy/sell/skip at each day with a holding flag. Memo is O(n). Trying every pair of "
            "cut points to split into k transactions is unnecessary once you see unlimited k."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "Implemented: scan adjacent pairs and add prices[i]-prices[i-1] whenever it is positive. That is "
            "the sum of every uphill edge. "
            "DP twin: cash = max(cash, hold + price), hold = max(hold, cash - price), with cash=0 and hold=-inf, "
            "left to right. The two are equal because an optimal DP plan sells every ascent and never holds "
            "through a drop. "
            "Base of greedy: profit 0. Base of DP: cash 0, hold -inf. "
            "Traversal: i from 1 to n-1. Space O(1)."
        ),
        "why": (
            "If a price sequence goes a < b < c, (b-a)+(c-b) = c-a, so summing adjacent gains matches a single "
            "valley-to-peak sale. If it goes a > b, that edge is skipped; you would never buy at a to sell at b. "
            "Therefore summing the positive edges captures every useful transaction and nothing else. The hold/cash "
            "machine reaches the same number because its optimal policy is exactly 'buy on up, sell before down'."
        ),
        "walkthrough": (
            "prices = [3, 1, 4, 2, 6]. "
            "3->1 drop, add 0. 1->4 add 3. 4->2 drop. 2->6 add 4. Profit 7. "
            "Same as buy at 1 sell at 4, buy at 2 sell at 6. "
            "Hold/cash: after 3, hold=-3 cash=0; after 1, hold=-1 cash=0; after 4, hold=-1 cash=3; after 2, hold=-1 cash=3; after 6, cash=7."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Monotone decreasing: 0",
            "Monotone increasing: last - first, equal to the sum of all adjacent diffs",
            "One price: 0",
        ],
        "mistakes": [
            "Thinking you may hold two shares",
            "Skipping a small uphill because a later peak looks better; with unlimited trades you should take both",
            "Applying a cooldown or a two-transaction cap from a sibling problem",
        ],
        "takeaway": "Stock II is sum of uphill edges; the hold/cash machine is the same policy written as DP.",
        "alternatives": (
            "Explicit state machine: cash, hold updated from the previous day. Prefer that write-up if the "
            "interviewer is steering toward stock III/IV. The uphill sum is the fastest to code for this problem alone."
        ),
    },
    248: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1 = buy2 = -10**18
        sell1 = sell2 = 0
        for price in prices:
            buy1 = max(buy1, -price)
            sell1 = max(sell1, buy1 + price)
            buy2 = max(buy2, sell1 - price)
            sell2 = max(sell2, buy2 + price)
        return sell2
""",
        "plain": (
            "At most two buy/sell transactions on a one-share inventory. A second buy may happen only after the "
            "first sell. Maximize profit; using zero or one transaction is allowed."
        ),
        "pattern": (
            "Four-state machine, one pair of (buy, sell) per transaction index. This is stock IV with k=2, "
            "unrolled so you can name the states buy1, sell1, buy2, sell2."
        ),
        "brute": (
            "Split the timeline at every index i and run one-transaction Kadane (best profit) on prices[:i] and "
            "on prices[i:]. O(n^2) if each half is O(n), or O(n) if you precompute best-from-left and best-from-right. "
            "DFS with a remaining-k counter is the exponential version."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "State: buy1 = best profit after the first buy (typically negative); sell1 after completing the first "
            "sale; buy2 after the second buy (sell1 minus a later price); sell2 after the second sale. "
            "Transition, left to right, using the same day's price in order buy1 -> sell1 -> buy2 -> sell2: "
            "buy1 = max(buy1, -price); sell1 = max(sell1, buy1 + price); "
            "buy2 = max(buy2, sell1 - price); sell2 = max(sell2, buy2 + price). "
            "Using today's updated left state is safe: a buy and sell on the same day nets zero extra and is "
            "equivalent to skipping that transaction. "
            "Base: buys = -inf, sells = 0 (zero profit from unused sales). "
            "Space: four integers."
        ),
        "why": (
            "Any plan uses 0, 1, or 2 transactions. The four states store the best prefix plan that currently "
            "sits at each of those milestones. Because a later transaction can only start from a completed earlier "
            "sale, feeding sell1 into buy2 sequences the two trades. Taking max with the previous value of each "
            "state is how 'do nothing today' stays available."
        ),
        "walkthrough": (
            "prices = [1, 4, 2, 6]. "
            "price 1: buy1=-1, sell1=0, buy2=-1, sell2=0. "
            "price 4: buy1=-1, sell1=3, buy2=-1, sell2=3. "
            "price 2: buy1=-1, sell1=3, buy2=1, sell2=3. "
            "price 6: buy1=-1, sell1=5, buy2=1, sell2=7. "
            "Return 7 (buy 1 sell 4 for 3, buy 2 sell 6 for 4)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Fewer than two uphill moves: the second pair stays at the one-trade profit or 0",
            "Strictly decreasing: 0",
            "The best plan uses only one trade; sell2 still tracks it because buy2/sell2 can no-op",
        ],
        "mistakes": [
            "Allowing a second buy before the first sell (using -price for buy2 instead of sell1 - price)",
            "Resetting sell2 from 0 every day instead of maxing with its history",
            "Thinking two transactions must be used even when one is better",
        ],
        "takeaway": "Stock III is four rolling states: first buy, first sell, second buy, second sell.",
        "alternatives": (
            "Precompute best profit on the left of i and on the right of i, then max left[i]+right[i]. O(n) time, "
            "O(n) space, and a useful picture of the split. The four-state pass is tighter."
        ),
    },
    249: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        n = len(prices)
        if n == 0 or k == 0:
            return 0
        if k >= n // 2:
            profit = 0
            for i in range(1, n):
                if prices[i] > prices[i - 1]:
                    profit += prices[i] - prices[i - 1]
            return profit

        buy = [-10**18] * (k + 1)
        sell = [0] * (k + 1)
        for price in prices:
            for t in range(1, k + 1):
                buy[t] = max(buy[t], sell[t - 1] - price)
                sell[t] = max(sell[t], buy[t] + price)
        return sell[k]
""",
        "plain": (
            "At most k buy/sell transactions, one share at a time, sell before the next buy. Maximize profit. "
            "When k is huge the cap disappears and the problem collapses to unlimited trades (stock II)."
        ),
        "pattern": (
            "General k-transaction state machine: buy[t] and sell[t] for t = 1..k. The important interview "
            "optimization: if k >= n//2 you cannot actually complete more than n//2 trades (each needs a buy day "
            "and a later sell day), so switch to the uphill-sum of stock II instead of an O(kn) loop."
        ),
        "brute": (
            "DFS on (day, remaining transactions, holding). Exponential. The split-the-array-into-k-segments "
            "view is O(k n^2) if each segment runs Kadane, which is the slow DP some people write first."
        ),
        "brute_complexity": ("O(k * n^2)", "O(k n)"),
        "optimal": (
            "If k == 0 or there are no prices, profit is 0. If k >= n//2, return the stock-II uphill sum. "
            "Otherwise: "
            "State: buy[t] = best profit after the t-th buy on the prefix so far; sell[t] after the t-th sell. "
            "Transition for each price, t from 1 to k: "
            "buy[t] = max(buy[t], sell[t-1] - price); sell[t] = max(sell[t], buy[t] + price). "
            "sell[0] stays 0 (no completed trade). "
            "Base: buy[*] = -inf, sell[*] = 0. "
            "Traversal: days outer, transaction index inner. Using the just-updated buy[t] for sell[t] on the "
            "same day is the usual same-day no-op. "
            "Space: two arrays of length k+1. "
            "Answer sell[k] (using fewer than k trades is already folded in because extra t layers can stay at 0)."
        ),
        "why": (
            "The t-th buy can only be funded by a completed (t-1)-st sell, which is the sell[t-1] - price edge. "
            "The t-th sell closes that buy. Taking max with the stored state is 'skip this day for this t'. "
            "When k is at least n//2, the transaction cap is not binding: an optimal unlimited plan never needs "
            "more than one trade per adjacent ascent, and there are at most n-1 ascents and at most n//2 "
            "non-overlapping buy/sell pairs. Falling back to summing those ascents is therefore exact and avoids "
            "a large k."
        ),
        "walkthrough": (
            "k = 2, prices = [1, 4, 2, 6] (n//2 = 2, k is not greater, so run the arrays). "
            "t=1,2; buy=[-inf,-inf,-inf], sell=[0,0,0]. "
            "price 1: buy[1]=-1, sell[1]=0; buy[2]=-1, sell[2]=0. "
            "price 4: buy[1]=-1, sell[1]=3; buy[2]=-1, sell[2]=3. "
            "price 2: buy[1]=-1, sell[1]=3; buy[2]=1, sell[2]=3. "
            "price 6: buy[1]=-1, sell[1]=5; buy[2]=1, sell[2]=7. Return 7. "
            "If k were 100 with n=4, k >= 2, so we would instead add 3 + 4 = 7 directly as unlimited trades."
        ),
        "complexity": ("O(n) when k >= n//2, else O(k n)", "O(k)"),
        "edges": [
            "k = 0 or empty prices: 0",
            "k = 1: reduces to one-transaction stock I (best single valley-peak)",
            "k huge: must take the unlimited shortcut both for speed and for matching stock II",
            "All decreasing: 0 for any k",
        ],
        "mistakes": [
            "Skipping the k >= n//2 shortcut and TLE'ing on large k",
            "Updating t from k down to 1 without copying old states, which can reuse a sale twice in one day incorrectly depending on layout; the 1..k order with sell[t-1] is the safe one",
            "Using buy[t] = max(buy[t], -price) for t>1, which forgets that the second buy is paid from prior profit",
            "Returning buy[k] or sell[0]",
        ],
        "takeaway": "Stock IV: if k >= n//2 do unlimited uphills; else DP buy[t]/sell[t] for t=1..k from previous sells.",
        "alternatives": (
            "dp[t][i] = max profit using at most t trades on prices[:i], with a rest-day max-hold helper. O(k n) "
            "too. The two rolling arrays above are the compressed form."
        ),
    },
    250: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        prev2, prev1 = 0, 1
        for _ in range(2, n + 1):
            prev2, prev1 = prev1, prev1 + prev2
        return prev1
""",
        "plain": (
            "Return the nth Fibonacci number with F(0)=0, F(1)=1, and F(n)=F(n-1)+F(n-2) afterward."
        ),
        "pattern": (
            "The base case of 1D DP. Same recurrence as climbing stairs, with a different indexing of the bases. "
            "Interviews want the iterative two-variable form, not naive recursion."
        ),
        "brute": (
            "return fib(n-1)+fib(n-2) with fib(0)/fib(1) bases. Exponential duplicate work. Memo or an array fixes it."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: the pair (F(i-2), F(i-1)) while computing F(i). "
            "Transition: F(i) = F(i-1)+F(i-2). "
            "Base: F(0)=0, F(1)=1; if n<=1 return n. "
            "Traversal: i from 2 to n. "
            "Space: two integers; a full array is optional teaching scaffolding."
        ),
        "why": (
            "The definition is already the recurrence. Caching the last two terms is sufficient because the next "
            "term never looks further back. Returning n for n<=1 encodes the two bases without a table."
        ),
        "walkthrough": (
            "n = 6. prev2=0, prev1=1. "
            "i=2: (1, 1). i=3: (1, 2). i=4: (2, 3). i=5: (3, 5). i=6: (5, 8). Return 8."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "n = 0 returns 0",
            "n = 1 returns 1",
        ],
        "mistakes": [
            "Using F(1)=0 or returning F(n+1)",
            "Naive recursion on even moderate n",
            "Building an array of size n and then indexing n when you allocated n slots instead of n+1",
        ],
        "takeaway": "Fibonacci is iterative 1D DP: two rolling integers from F(0)=0 and F(1)=1.",
        "alternatives": "Memoized recursion, a full dp array, or matrix exponentiation in O(log n) for huge n.",
    },
}
