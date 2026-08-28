"""Content for sprints 251-270."""

PROBLEMS = {
    251: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ways = [1] * n
        for _ in range(1, m):
            for col in range(1, n):
                ways[col] += ways[col - 1]
        return ways[-1]
""",
        "plain": (
            "A robot starts at the top-left of an m by n grid and may only step right or down. "
            "Count how many paths reach the bottom-right cell."
        ),
        "pattern": (
            "Grid DP. State ways[r][c] is the number of ways to reach cell (r, c). Every path is a "
            "sequence of (m-1) downs and (n-1) rights, so the count also equals C(m+n-2, m-1)."
        ),
        "brute": (
            "Recurse from (0, 0): branch right and down, add the two sub-results, memoize cells. "
            "Without memo the tree is exponential; with memo it is already the 2-D DP."
        ),
        "brute_complexity": ("O(2^{m+n})", "O(m+n)"),
        "optimal": (
            "State: ways[c] = number of paths that reach the current row at column c. "
            "Transition: ways[c] += ways[c-1], because the cell is entered from above (old ways[c]) "
            "or from the left (already-updated ways[c-1]). "
            "Base: first row is all 1s (only rights) and ways[0] stays 1 down the first column (only downs). "
            "Order: rows top to bottom, columns left to right. "
            "Space: one row of n integers; the previous row is overwritten in place."
        ),
        "why": (
            "Every path into (r, c) ends with either a down into that cell or a right into that cell. "
            "Those two incoming streams are disjoint and cover every legal path, so adding them is exact. "
            "The first row and column have only one incoming direction, which seeds the recurrence."
        ),
        "walkthrough": (
            "m=3, n=3. Start ways = [1, 1, 1]. "
            "Row 1: col1 becomes 1+1=2, col2 becomes 1+2=3, ways=[1, 2, 3]. "
            "Row 2: col1 becomes 2+1=3, col2 becomes 3+3=6. Answer 6, matching C(4, 2)."
        ),
        "complexity": ("O(m*n)", "O(n)"),
        "edges": [
            "1x1 grid: one empty path, answer 1.",
            "A single row or single column: exactly one path.",
        ],
        "mistakes": [
            "Off-by-one on the number of moves: it is (m-1)+(n-1), not m+n.",
            "Filling the DP right-to-left so the left neighbor is already the new row.",
        ],
        "takeaway": (
            "Unique-path counts add the two incoming directions; one rolling row is enough."
        ),
        "alternatives": (
            "Combinatorics: return math.comb(m + n - 2, m - 1). Same answer in O(min(m, n)) arithmetic. "
            "Full m by n table is the interview-friendly picture before compressing to one row."
        ),
    },
    252: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])
        ways = [0] * cols
        ways[0] = 1
        for r in range(rows):
            for c in range(cols):
                if obstacleGrid[r][c] == 1:
                    ways[c] = 0
                elif c > 0:
                    ways[c] += ways[c - 1]
        return ways[-1]
""",
        "plain": (
            "Same robot, same only-right-or-down rule, but some cells are blocked. "
            "Blocked cells cannot be entered. Return how many paths still reach the finish."
        ),
        "pattern": (
            "Grid DP with a kill switch. The unique-paths recurrence still holds, except a blocked "
            "cell contributes zero ways and cuts off anything that would have come through it."
        ),
        "brute": (
            "DFS from the start, skip blocked cells and out-of-bounds, count arrivals at the finish. "
            "Memoizing by cell is the 2-D DP."
        ),
        "brute_complexity": ("O(2^{m+n})", "O(m+n)"),
        "optimal": (
            "State: ways[c] after processing row r is paths to (r, c). "
            "Transition: if the cell is an obstacle, ways[c] = 0; else ways[c] += ways[c-1] "
            "(above is the old ways[c], left is the new ways[c-1]). "
            "Base: ways[0] starts at 1, then the start cell itself zeros it if blocked. "
            "Order: rows top-down, columns left-right so left is current row and 'above' is previous. "
            "Space: one row."
        ),
        "why": (
            "A blocked cell is a node with out-degree zero in the path DAG. Setting its count to 0 "
            "propagates the cut: every later cell that had only that incoming route also becomes 0. "
            "Unblocked cells still sum two disjoint incoming streams."
        ),
        "walkthrough": (
            "Grid [[0, 0, 0], [0, 1, 0], [0, 0, 0]]. "
            "Start ways=[1, 0, 0]. Row 0: [1, 1, 1]. "
            "Row 1 hits the middle obstacle: [1, 0, 1] (right cell gets 0 from left plus 1 from above). "
            "Row 2: col0 stays 1, col1 = 0+1=1, col2 = 1+1=2. Answer 2 (around the block, two sides)."
        ),
        "complexity": ("O(m*n)", "O(n)"),
        "edges": [
            "Start cell blocked: answer 0.",
            "Finish cell blocked: answer 0.",
            "A whole first row or column blocked mid-way zeros the rest of that line.",
        ],
        "mistakes": [
            "Forgetting to zero the rolling cell on an obstacle, so leftover 'above' ways leak through.",
            "Treating obstacle as 0 and empty as 1, the opposite of the grid encoding.",
        ],
        "takeaway": (
            "Obstacles set a DP cell to zero; the rest is the same two-incoming-path addition."
        ),
    },
    253: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
""",
        "plain": (
            "Given two strings, find the length of the longest sequence of characters that appears "
            "in both, not necessarily contiguously, but in order."
        ),
        "pattern": (
            "Classic 2-D string DP. Compare prefixes text1[:i] and text2[:j]. A match extends the "
            "diagonal; a mismatch takes the better of dropping one character from either string."
        ),
        "brute": (
            "Generate all subsequences of one string and test which are subsequences of the other. "
            "2^min(m,n) subsequences."
        ),
        "brute_complexity": ("O(2^{min(m,n)} * max(m, n))", "O(min(m, n))"),
        "optimal": (
            "State: dp[i][j] = LCS length of text1[:i] and text2[:j]. "
            "Transition: if text1[i-1] == text2[j-1], dp[i][j] = dp[i-1][j-1] + 1; else "
            "dp[i][j] = max(dp[i-1][j], dp[i][j-1]). "
            "Base: dp[0][*] = dp[*][0] = 0 (empty prefix). "
            "Order: increasing i, then j, so the three parents already exist. "
            "Space: two rows (or one plus a diagonal save) drop the table to O(min(m, n))."
        ),
        "why": (
            "If the last characters match they belong in some optimal LCS of those prefixes, so the "
            "problem shrinks to the two shorter prefixes. If they differ, at least one of them is "
            "not in the LCS, so the answer is the better of the two drop-one subproblems. Empty "
            "prefixes have LCS 0, which anchors the table."
        ),
        "walkthrough": (
            "text1='axbyc', text2='abc'. "
            "Match 'a' -> 1, then 'x' vs 'b' takes max(drop x, drop b). "
            "'b' matches later -> 2, 'y' skipped, 'c' matches -> 3. "
            "Table corner is 3 (a, b, c)."
        ),
        "complexity": ("O(m*n)", "O(m*n)"),
        "edges": [
            "No shared characters: answer 0.",
            "One string empty: answer 0.",
            "Identical strings: answer is the length.",
        ],
        "mistakes": [
            "Using dp[i-1][j-1] on a mismatch (that would be longest common substring thinking).",
            "Returning the subsequence string when the problem only asks for length.",
        ],
        "takeaway": (
            "LCS: match takes the diagonal plus one; mismatch takes max of skip-left or skip-up."
        ),
        "alternatives": (
            "Keep only the previous row. On a match you need the old diagonal, so stash prev_diag "
            "before overwriting dp[j]. Time still O(m*n), space O(n)."
        ),
    },
    254: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        cash = 0
        hold = -prices[0]
        for price in prices[1:]:
            next_cash = max(cash, hold + price - fee)
            next_hold = max(hold, cash - price)
            cash, hold = next_cash, next_hold
        return cash
""",
        "plain": (
            "You may buy and sell the stock as many times as you like, but every completed sale "
            "pays a fixed fee. You never hold more than one share. Return the maximum net profit."
        ),
        "pattern": (
            "Two-state stock DP: cash (not holding) and hold (holding one share). The fee is charged "
            "on the sell transition so you do not pay it on a buy that never sells."
        ),
        "brute": (
            "Recurse on day and holding flag, try buy / sell / skip. Exponential without memo; "
            "with memo it is O(n) states."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State after considering prices[:i]: cash = best profit with no share, hold = best profit "
            "while holding a share (usually negative early on). "
            "Transition: next_cash = max(stay cash, sell = hold + price - fee); "
            "next_hold = max(stay hold, buy = cash - price). Use snapshots so one day does not "
            "sell and rebuy from the same update. "
            "Base: cash=0, hold=-prices[0]. Order: left to right. Space: two integers."
        ),
        "why": (
            "At each price the optimal strategy is either idle or a single buy/sell. Charging the "
            "fee only when converting hold -> cash means a leftover hold at the end is never "
            "forced into a fee-paying sale. Independent snapshots keep the two transitions from "
            "sharing a share on the same day in a way that would skip the fee incorrectly; selling "
            "then buying the same day is dominated because you pay the fee for zero net position."
        ),
        "walkthrough": (
            "prices=[2, 7, 1, 8], fee=2. "
            "Start cash=0, hold=-2. "
            "Price 7: sell  -2+7-2=3, cash=3; hold stays -2 (buying at 7 from cash 0 is worse). "
            "Price 1: cash stays 3; buy 3-1=2, hold=max(-2, 2)=2. "
            "Price 8: sell 2+8-2=8, cash=8. Answer 8 (buy 2 sell 7, buy 1 sell 8, fees 4, gross 12)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Fee larger than every uptick: answer 0 (never sell).",
            "Single day: cannot complete a trade, answer 0.",
            "Strictly decreasing prices: answer 0.",
        ],
        "mistakes": [
            "Subtracting the fee on buy instead of sell (or twice).",
            "Updating cash then hold from the new cash without realizing same-day sell+buy pays an extra fee; snapshots avoid the debate.",
        ],
        "takeaway": (
            "Fee-stock DP is two scalars: sell into cash with -fee, buy into hold with -price."
        ),
    },
    255: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m = len(word1)
        n = len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    delete_cost = dp[i - 1][j]
                    insert_cost = dp[i][j - 1]
                    replace_cost = dp[i - 1][j - 1]
                    dp[i][j] = 1 + min(delete_cost, insert_cost, replace_cost)
        return dp[m][n]
""",
        "plain": (
            "Turn word1 into word2 with the fewest insertions, deletions, and replacements. "
            "Each edit costs one. Return that minimum count (Levenshtein distance)."
        ),
        "pattern": (
            "2-D prefix DP on two strings. dp[i][j] is the cheapest alignment of word1[:i] with "
            "word2[:j]. A matching pair is free; otherwise you pay one for delete, insert, or replace."
        ),
        "brute": (
            "From (i, j), try replace/delete/insert/skip-if-equal and recurse. Exponential without "
            "memo; the memoized recursion is the same table."
        ),
        "brute_complexity": ("O(3^{m+n})", "O(m+n)"),
        "optimal": (
            "State: dp[i][j] = min edits to turn word1[:i] into word2[:j]. "
            "Transition: equal last chars -> dp[i-1][j-1] (no edit). Else 1 + min( "
            "dp[i-1][j] delete word1[i-1], "
            "dp[i][j-1] insert word2[j-1], "
            "dp[i-1][j-1] replace). "
            "Base: dp[i][0] = i (delete everything), dp[0][j] = j (insert everything). "
            "Order: i then j increasing. "
            "Space: two rows / one row plus diagonal, O(min(m, n))."
        ),
        "why": (
            "An optimal alignment ends in one of four local actions on the last characters. "
            "If they already match, an extra replace would be wasteful, so you keep both. "
            "If not, delete, insert, and replace are the only ways to consume those characters, "
            "and each leaves a strictly smaller pair of prefixes. Empty-to-nonempty cost is "
            "exactly the leftover length, which fills the first row and column."
        ),
        "walkthrough": (
            "word1='cart', word2='cat'. Empty prefixes cost their lengths. "
            "'c' and then 'a' match, so dp after 'ca' vs 'ca' is 0. "
            "'r' vs 't' pays 1 (replace r with t, or insert t then delete r). "
            "Final 't' vs 't' copies the diagonal from 'car' vs 'ca'. "
            "That diagonal is 1 (delete r). Answer 1."
        ),
        "complexity": ("O(m*n)", "O(m*n)"),
        "edges": [
            "Either string empty: answer is the other length.",
            "Identical strings: 0.",
            "No shared letters: replace the overlapping prefix and insert or delete the rest; the table still applies.",
        ],
        "mistakes": [
            "Forgetting the first row/column (empty prefix costs).",
            "On a match, still taking min of the three edits instead of the free diagonal.",
            "Swapping insert and delete when reading the table (insert uses the left cell, delete the upper cell).",
        ],
        "takeaway": (
            "Edit distance: equal copies the diagonal; otherwise 1 + min(delete up, insert left, replace diag)."
        ),
        "alternatives": (
            "Rolling row: store prev_diag, then for each j overwrite dp[j] with the new distance. "
            "If you only need the number, you do not reconstruct the alignment."
        ),
    },
    256: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        n = len(t)
        ways = [0] * (n + 1)
        ways[0] = 1
        for char in s:
            for j in range(n, 0, -1):
                if char == t[j - 1]:
                    ways[j] += ways[j - 1]
        return ways[n]
""",
        "plain": (
            "Count how many (not necessarily contiguous) subsequences of s equal t exactly. "
            "Order in s is preserved; different index tuples count as different ways."
        ),
        "pattern": (
            "Knapsack-style string DP: s characters are items processed once, t prefixes are the "
            "capacity. A match may use or skip the s character. Rolling must go right-to-left like 0/1 knapsack."
        ),
        "brute": (
            "Recurse on (i, j): skip s[i], or if s[i]==t[j] also take it. 2^len(s) without memo."
        ),
        "brute_complexity": ("O(2^{len(s)})", "O(len(s))"),
        "optimal": (
            "State: ways[j] after scanning a prefix of s = number of ways to build t[:j]. "
            "Transition: walking s left to right, for j from n down to 1, if s-char == t[j-1] then "
            "ways[j] += ways[j-1] (the old ways[j] is 'skip this s-char', ways[j-1] is 'take it'). "
            "Base: ways[0] = 1 (one way to form the empty target), ways[j>0] start at 0. "
            "Order: each s character once; j descending so ways[j-1] is still the previous s-prefix. "
            "Space: O(len(t)). Forward j would reuse the current s-char twice (unbounded bug)."
        ),
        "why": (
            "Each s character can join at most one position of t in a given subsequence, so it is "
            "0/1. Adding ways[j-1] from the previous s prefix counts the tuples that now end at j. "
            "Descending j freezes that previous-prefix value. ways[0] stays 1 forever because "
            "skipping into the empty target is always legal."
        ),
        "walkthrough": (
            "s='aabb', t='ab'. ways=[1, 0, 0]. "
            "First 'a': j=1 matches, ways[1]+=ways[0] -> [1, 1, 0]. "
            "Second 'a': j=1 matches again, ways[1]+=1 -> [1, 2, 0]. "
            "First 'b': j=2 matches, ways[2]+=ways[1]=2 -> [1, 2, 2]. "
            "Second 'b': ways[2]+=2 -> 4. Four index pairs: a1-b1, a1-b2, a2-b1, a2-b2."
        ),
        "complexity": ("O(len(s)*len(t))", "O(len(t))"),
        "edges": [
            "t empty: 1 (the empty subsequence).",
            "t longer than s: 0.",
            "No matches: stays 0.",
        ],
        "mistakes": [
            "Rolling j upward: ways[j-1] already includes the current s-char, so you overcount.",
            "Resetting ways[0] to 0 after the first character.",
            "Using modular arithmetic when this problem's counts fit in 32-bit on LeetCode but Python needs no MOD.",
        ],
        "takeaway": (
            "Distinct subsequences is 0/1 knapsack on string prefixes: roll the t-dimension backwards."
        ),
        "alternatives": (
            "Full dp[i][j] table: if s[i-1]==t[j-1] then dp[i-1][j-1]+dp[i-1][j], else dp[i-1][j]. "
            "Easier to draw; same recurrence as the rolling array."
        ),
    },
    257: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 2]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                token = p[j - 1]
                if token == "*":
                    dp[i][j] = dp[i][j - 2]
                    prev = p[j - 2]
                    if prev == s[i - 1] or prev == ".":
                        dp[i][j] = dp[i][j] or dp[i - 1][j]
                elif token == s[i - 1] or token == ".":
                    dp[i][j] = dp[i - 1][j - 1]
        return dp[m][n]
""",
        "plain": (
            "Decide whether the whole string s matches the whole pattern p. p may contain '.' "
            "(any one character) and '*' (zero or more of the immediately previous token). "
            "'*' always binds that previous token, never the next one."
        ),
        "pattern": (
            "Boolean prefix DP: dp[i][j] means s[:i] matches p[:j]. A '*' is a two-character token "
            "with the char before it, so transitions look two pattern cells left, or one string cell up "
            "when you consume another copy of that char."
        ),
        "brute": (
            "Recursive match with backtracking: on '*' try consume-zero or consume-one-and-stay. "
            "Exponential overlapping subproblems; memo (i, j) becomes this DP."
        ),
        "brute_complexity": ("O(2^{len(s)+len(p)})", "O(len(s)+len(p))"),
        "optimal": (
            "State: dp[i][j] is True iff s[:i] matches p[:j]. "
            "Transition: if p[j-1] is not '*', dp[i][j] = dp[i-1][j-1] when p[j-1] equals s[i-1] or is '.'. "
            "If p[j-1] == '*', two options: (1) use zero copies: dp[i][j-2] (drop the 'x*' pair); "
            "(2) use one more copy: if p[j-2] matches s[i-1] or is '.', then dp[i-1][j] "
            "(same pattern, one fewer string char). "
            "Base: dp[0][0] = True. Empty string vs nonempty pattern: only a sequence of 'x*' pairs "
            "can match, so for j>=2 if p[j-1]=='*' then dp[0][j] = dp[0][j-2]. "
            "Order: i then j increasing; '*' looks at j-2 and i-1, both already filled. "
            "Empty pattern matches only the empty string besides those starred prefixes."
        ),
        "why": (
            "A '*' never stands alone; it always quantifies p[j-2]. Zero copies delete that pair "
            "from the pattern. One-or-more copies peel one matching character off s while keeping "
            "the '*' so it can fire again. '.' is just a wildcard equality test. The empty-string "
            "base is the only place a pattern can succeed without consuming s, and that happens "
            "exactly when every token is a starred pair taking zero copies."
        ),
        "walkthrough": (
            "s='xaab', p='xa*b'. "
            "dp[0][0]=T. Pattern has no leading x* on empty s besides nothing. "
            "Match 'x' diagonally. Then 'a*' can take zero (leave 'x' vs 'x') or eat 'a's. "
            "After consuming two 'a's, pattern index still on '*'; last 'b' matches 'b'. "
            "Corner True. If p were 'xa*c', the final letter would fail both the zero-copy and "
            "one-more-copy branches."
        ),
        "complexity": ("O(len(s)*len(p))", "O(len(s)*len(p))"),
        "edges": [
            "s empty, p='a*b*': True via the first-row star chain.",
            "p empty, s nonempty: False.",
            "p='.*' matches everything (dot-star).",
            "Consecutive stars are valid as separate tokens (each binds its own previous char).",
        ],
        "mistakes": [
            "Treating '*' as matching any sequence by itself instead of binding p[j-2].",
            "Forgetting the empty-string first row: 'a*' against '' must be True.",
            "Using dp[i][j-1] for a star (that would mean the star binds nothing / one char in p, wrong).",
            "Allowing the 'one more copy' branch when p[j-2] does not match s[i-1].",
        ],
        "takeaway": (
            "Regex DP: '*' is the pair (prev, *); zero copies look at j-2, more copies look at i-1 with same j."
        ),
        "alternatives": (
            "Top-down memo on (i, j) with the same cases is easier to write first, then flatten to the table. "
            "This is not wildcard matching (LeetCode 44), where '*' eats any sequence without a previous token."
        ),
    },
    258: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m = len(s1)
        n = len(s2)
        if m + n != len(s3):
            return False
        can = [False] * (n + 1)
        can[0] = True
        for j in range(1, n + 1):
            can[j] = can[j - 1] and s2[j - 1] == s3[j - 1]
        for i in range(1, m + 1):
            can[0] = can[0] and s1[i - 1] == s3[i - 1]
            for j in range(1, n + 1):
                take_s1 = can[j] and s1[i - 1] == s3[i + j - 1]
                take_s2 = can[j - 1] and s2[j - 1] == s3[i + j - 1]
                can[j] = take_s1 or take_s2
        return can[n]
""",
        "plain": (
            "Check whether s3 is some merge of s1 and s2 that keeps the relative order of both "
            "inputs. Every character of s3 comes from the front of the unused suffix of s1 or of s2."
        ),
        "pattern": (
            "2-D boolean DP on how many characters you have consumed from each string. The next "
            "s3 character must equal the next unused character of s1 or of s2."
        ),
        "brute": (
            "Recurse with two pointers into s1 and s2; branch when both heads match s3. Exponential "
            "without memo."
        ),
        "brute_complexity": ("O(2^{m+n})", "O(m+n)"),
        "optimal": (
            "State: can[j] after using i chars of s1 is whether s3[:i+j] is an interleaving of "
            "s1[:i] and s2[:j]. "
            "Transition: True if (can[j] from previous i and s1[i-1]==s3[i+j-1]) or "
            "(can[j-1] current i and s2[j-1]==s3[i+j-1]). "
            "Base: can[0]=True; first row uses only s2 against s3; first column only s1. "
            "Lengths must match or the answer is immediately False. "
            "Order: i then j; rolling one n+1 boolean row. Space O(n)."
        ),
        "why": (
            "Any interleaving is a lattice path from (0,0) to (m,n). You can reach (i, j) only from "
            "(i-1, j) or (i, j-1), and only when the consumed character equals s3[i+j-1]. "
            "Boolean OR along those edges is reachability on a DAG."
        ),
        "walkthrough": (
            "s1='ab', s2='cd', s3='acbd'. Lengths 2+2=4. "
            "After s2-only: 'c' matches s3[0], 'd' does not match s3[1]='c', so first row [T, T, F]. "
            "i=1 ('a'): can[0] stays T ('a'=='a'); can[1] from s2 ('c'=='c') True; can[2] fails. "
            "i=2 ('b'): can[1] from s1 ('b'=='b') True; can[2] from s2 ('d'=='d') True. Answer True "
            "(a then c then b then d)."
        ),
        "complexity": ("O(m*n)", "O(n)"),
        "edges": [
            "len(s1)+len(s2) != len(s3): False even if characters look similar.",
            "One of s1/s2 empty: s3 must equal the other string.",
            "Shared prefixes that force a later dead-end (greedy pick is not enough; DP is).",
        ],
        "mistakes": [
            "Skipping the length check.",
            "Two-pointer greedy: when both heads match, picking one locally can fail a later unique char.",
            "Indexing s3 as i+j instead of i+j-1.",
        ],
        "takeaway": (
            "Interleaving is reachability on a grid: consume s1 down or s2 right, matching s3 along the path."
        ),
    },
    259: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        balloons = [1] + nums + [1]
        size = len(balloons)
        dp = [[0] * size for _ in range(size)]
        for gap in range(2, size):
            for left in range(0, size - gap):
                right = left + gap
                for last in range(left + 1, right):
                    coins = balloons[left] * balloons[last] * balloons[right]
                    coins += dp[left][last] + dp[last][right]
                    if coins > dp[left][right]:
                        dp[left][right] = coins
        return dp[0][size - 1]
""",
        "plain": (
            "Balloons sit in a row, each with a number. Bursting one scores the product of its "
            "neighbors' numbers at that moment (missing ends count as 1) and the row closes the gap. "
            "Choose a burst order that maximizes the total score."
        ),
        "pattern": (
            "Interval DP. Reverse the timeline: decide which balloon in an open interval (left, right) "
            "is burst last. Then the two sub-intervals are independent, and the last burst always "
            "sees the still-alive walls left and right."
        ),
        "brute": (
            "Try every permutation of burst order, resimulate the array each time. n! orders."
        ),
        "brute_complexity": ("O(n! * n)", "O(n)"),
        "optimal": (
            "Pad the row with virtual 1s: balloons = [1] + nums + [1]. "
            "State: dp[left][right] = max coins from bursting every balloon strictly between left and right, "
            "with balloons[left] and balloons[right] still alive as walls. "
            "Transition: for last in (left, right), coins = balloons[left]*balloons[last]*balloons[right] "
            "+ dp[left][last] + dp[last][right]. Take the max over last. "
            "Base: gap=1 (adjacent walls, empty interior) stays 0. "
            "Order: increasing gap = right-left, so both subintervals are shorter and already known. "
            "Answer dp[0][n+1] after padding."
        ),
        "why": (
            "The last balloon burst inside (left, right) is the only one that still sees both walls. "
            "Everything burst before it lives entirely in (left, last) or (last, right), and those "
            "regions never interact because last is still standing until the very end of this interval. "
            "Enumerating last therefore partitions the problem without missing an order. Padding 1s "
            "makes the real ends ordinary walls so the same formula applies at the boundaries."
        ),
        "walkthrough": (
            "nums=[4, 2], padded [1, 4, 2, 1]. "
            "Length-2 interiors: burst 4 between 1 and 2 scores 8; burst 2 between 4 and 1 scores 8. "
            "Full interval (0, 3): last=4 scores 1*4*1 + 0 + 8 = 12; last=2 scores 1*2*1 + 8 + 0 = 10. "
            "Best 12 (burst 2 first for 8, then 4 against the two 1s for 4)."
        ),
        "complexity": ("O(n^3)", "O(n^2)"),
        "edges": [
            "Single balloon: score is 1 * val * 1.",
            "All ones: every product is 1, order does not matter.",
            "Empty nums: padded [1, 1], answer 0.",
        ],
        "mistakes": [
            "Thinking dp[i][j] bursts i and j themselves; the state is the open interval (left, right).",
            "Filling by index i, j increasing instead of by interval length, so subproblems are missing.",
            "Forgetting to pad the 1s, then special-casing the real ends.",
            "Using currently-adjacent neighbors as if bursting first, not last.",
        ],
        "takeaway": (
            "Burst balloons last-inside-(L,R): pad 1s, length order, last burst scores walls * last."
        ),
        "alternatives": (
            "Top-down memo on (left, right) with the same last-burst loop. Same O(n^3). "
            "Do not sort or greedy-pick the largest balloon; local products depend on who remains."
        ),
    },
    260: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        ways = [0] * (amount + 1)
        ways[0] = 1
        for coin in coins:
            for cap in range(coin, amount + 1):
                ways[cap] += ways[cap - coin]
        return ways[amount]
""",
        "plain": (
            "You have unlimited coins of given denominations. Count how many unordered combinations "
            "sum to amount. Order does not matter: 1+2 and 2+1 are the same combination."
        ),
        "pattern": (
            "Unbounded knapsack for combinations. Loop coins in the outer loop so each denomination "
            "is considered in a fixed order and permutations collapse into one count."
        ),
        "brute": (
            "Recurse remaining amount and start-index into coins (to keep combinations ordered). "
            "Without memo, exponential."
        ),
        "brute_complexity": ("O(amount^{len(coins)})", "O(amount)"),
        "optimal": (
            "State: ways[cap] = combinations that sum to cap using coins processed so far. "
            "Transition: for each coin, for cap from coin to amount, ways[cap] += ways[cap-coin] "
            "(use one more of this coin; unbounded because we iterate cap upward). "
            "Base: ways[0] = 1. Order: coins outer, capacity inner ascending. "
            "Space: O(amount). Swapping the loops counts permutations instead."
        ),
        "why": (
            "Outer coin order imposes a canonical sequence (all 1s before all 2s before all 5s, say). "
            "Each combination is generated once along that sequence. Inner ascending capacity lets "
            "the same coin be reused, which is what unlimited supply means."
        ),
        "walkthrough": (
            "amount=4, coins=[1, 2, 3]. "
            "After 1s: ways=[1, 1, 1, 1, 1]. "
            "After 2s: cap2 -> 2, cap3 -> 2, cap4 -> 3. "
            "After 3s: cap3 -> 3, cap4 -> 4. "
            "Four combinations: 1+1+1+1, 1+1+2, 2+2, 1+3."
        ),
        "complexity": ("O(len(coins)*amount)", "O(amount)"),
        "edges": [
            "amount 0: 1 (take nothing).",
            "No coin can form the amount: 0.",
            "A coin larger than amount is simply skipped.",
        ],
        "mistakes": [
            "Looping amount outer and coins inner: that counts ordered sequences (permutations).",
            "Iterating cap downward with unlimited coins, which forbids reusing a coin.",
            "Confusing with Coin Change I (min number of coins, not number of combinations).",
        ],
        "takeaway": (
            "Coin Change II: coins outer for combinations, capacity upward for unbounded reuse."
        ),
    },
    261: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        if abs(target) > total or (total + target) % 2 != 0:
            return 0
        subset = (total + target) // 2
        ways = [0] * (subset + 1)
        ways[0] = 1
        for num in nums:
            for cap in range(subset, num - 1, -1):
                ways[cap] += ways[cap - num]
        return ways[subset]
""",
        "plain": (
            "Prefix each number with + or -. Count assignments whose signed sum equals target."
        ),
        "pattern": (
            "Split into two bags: P (plus) and N (minus). P - N = target and P + N = total, so "
            "P = (total + target) / 2. Then it is a 0/1 subset-sum count (knapsack)."
        ),
        "brute": (
            "Recurse on index, add or subtract nums[i]. 2^n assignments."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: ways[cap] = number of subsets of the processed prefix that sum to cap. "
            "Transition: 0/1 knapsack, cap from subset down to num, ways[cap] += ways[cap-num]. "
            "Base: ways[0]=1. Reject if |target|>total or total+target is odd (P would not be integer). "
            "Order: each num once, capacity descending. Space O(subset). "
            "Zeros double ways[cap] (the zero can sit in P or N without changing the subset sum)."
        ),
        "why": (
            "Every sign pattern is a partition of the array. The two linear equations fix the plus-bag "
            "sum uniquely. Counting subsets with that sum is therefore equivalent to counting sign "
            "patterns. Descending capacity ensures each number is used at most once."
        ),
        "walkthrough": (
            "nums=[1, 1, 2], target=0. total=4, P=2. "
            "First 1: ways=[1, 1, 0]. Second 1: [1, 2, 1]. Then 2: ways[2]+=ways[0] -> 2. "
            "Two patterns: +1+1-2 and -1-1+2."
        ),
        "complexity": ("O(n * sum(nums))", "O(sum(nums))"),
        "edges": [
            "target larger in absolute value than the total: 0.",
            "total+target odd: 0.",
            "Zeros in nums: they double the count for every already-reachable sum.",
        ],
        "mistakes": [
            "Using unbounded (upward) knapsack so a number is reused.",
            "Forgetting the parity check and indexing a fractional P.",
            "Offset DP on all sums from -total..total but then mishandling the shift by total.",
        ],
        "takeaway": (
            "Target sum is subset-sum count: P = (total+target)/2, then 0/1 knapsack."
        ),
        "alternatives": (
            "DP with offset: ways[i][sum+total] after i numbers. Clearer picture, O(n*total) space "
            "before rolling. Same idea."
        ),
    },
    262: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        best = triangle[-1][:]
        for row in range(len(triangle) - 2, -1, -1):
            for col in range(len(triangle[row])):
                best[col] = triangle[row][col] + min(best[col], best[col + 1])
        return best[0]
""",
        "plain": (
            "A triangle of numbers: row r has r+1 entries. From an entry you may step to either of "
            "the two touching entries on the next row. Return the minimum path sum from the apex to the base."
        ),
        "pattern": (
            "Bottom-up grid DP on a jagged array. Each cell only needs the two children already "
            "solved on the row below, so one rolling array of the last row is enough."
        ),
        "brute": (
            "DFS from the top, branch left/right child, take min. Exponential overlapping paths."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: best[col] = min path sum from this column in the current row down to the base. "
            "Transition: best[col] = triangle[row][col] + min(best[col], best[col+1]) where the two "
            "values are the already-finished row below. "
            "Base: copy the last row (from the bottom, path sum is the cell itself). "
            "Order: rows from n-2 up to 0, columns left to right (or any order; they only read the "
            "row below, which sits in best[col] and best[col+1] before this row overwrites col). "
            "Space: O(n) extra, or mutate the triangle in place."
        ),
        "why": (
            "Going bottom-up avoids the 'which parent' ambiguity of top-down: every cell has a well-"
            "defined pair of children. The min of those two children is the only choice that matters. "
            "Overwriting left-to-right is safe because best[col+1] is still the row below."
        ),
        "walkthrough": (
            "triangle = [[4], [2, 3], [1, 7, 5]]. "
            "Start best=[1, 7, 5]. "
            "Row [2, 3]: 2+min(1,7)=3, 3+min(7,5)=8 -> [3, 8, 5]. "
            "Apex: 4+min(3, 8)=7. Path 4-2-1."
        ),
        "complexity": ("O(n^2)", "O(n)"),
        "edges": [
            "Single cell: that value.",
            "Negative numbers: min still works; do not clamp at 0.",
        ],
        "mistakes": [
            "Top-down in-place without extra memory: a cell's value is needed by two parents and gets overwritten.",
            "Stepping to col-1 and col (wrong children); the children are col and col+1 on the next row.",
        ],
        "takeaway": (
            "Triangle min-path: start at the base, each cell adds min of its two children."
        ),
    },
    263: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        best = [0] * cols
        best[0] = grid[0][0]
        for c in range(1, cols):
            best[c] = best[c - 1] + grid[0][c]
        for r in range(1, rows):
            best[0] += grid[r][0]
            for c in range(1, cols):
                best[c] = grid[r][c] + min(best[c], best[c - 1])
        return best[-1]
""",
        "plain": (
            "Move only right or down through a grid of non-negative numbers. Return the minimum "
            "sum of cells along a path from the top-left to the bottom-right, including both ends."
        ),
        "pattern": (
            "Grid path DP, same skeleton as unique paths, but take min of the two incoming sums "
            "instead of adding way-counts."
        ),
        "brute": (
            "DFS right/down, accumulate sums, keep the min at the finish. Exponential."
        ),
        "brute_complexity": ("O(2^{m+n})", "O(m+n)"),
        "optimal": (
            "State: best[c] at row r is the min path sum to (r, c). "
            "Transition: best[c] = grid[r][c] + min(best[c] from above, best[c-1] from left). "
            "Base: first row is a prefix sum of the first grid row; first column accumulates downward. "
            "Order: top to bottom, left to right. Space: one row."
        ),
        "why": (
            "Every path into a cell ends with a step from the left or from above. The cheaper of "
            "those two prefixes plus the cell itself is optimal because grid values are included "
            "exactly once and there are no negative-cycle concerns on a DAG."
        ),
        "walkthrough": (
            "grid=[[1, 3, 1], [2, 4, 2]]. "
            "First row best=[1, 4, 5]. "
            "Row 1: col0=1+2=3; col1=4+min(3,4)=7; col2=2+min(7,5)=7. "
            "Answer 7 via 1-3-1-2."
        ),
        "complexity": ("O(m*n)", "O(n)"),
        "edges": [
            "1x1 grid: the single cell.",
            "A single row or column: forced prefix/column sum.",
        ],
        "mistakes": [
            "Forgetting to include the starting cell.",
            "Allowing left/up moves, which the problem forbids and which would need extra care.",
        ],
        "takeaway": (
            "Min path sum is unique-paths DP with min of incoming prefixes instead of a sum of counts."
        ),
    },
    264: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        rows = len(dungeon)
        cols = len(dungeon[0])
        inf = 10**9
        need = [inf] * (cols + 1)
        need[cols - 1] = 1
        for r in range(rows - 1, -1, -1):
            for c in range(cols - 1, -1, -1):
                required = min(need[c], need[c + 1]) - dungeon[r][c]
                if required < 1:
                    required = 1
                need[c] = required
        return need[0]
""",
        "plain": (
            "A knight walks only right or down through a dungeon. Each cell adds (orb) or subtracts "
            "(trap) health. Health must stay at least 1 after every cell, including the start and "
            "the princess cell. Return the minimum initial health that makes some path survivable."
        ),
        "pattern": (
            "Grid DP computed from the princess backward. Forward min-path-sum fails because a "
            "large orb later cannot rescue an earlier death; you must track health needed, not health gained."
        ),
        "brute": (
            "Try every path, simulate health, track the lowest point, convert to required start HP. "
            "Exponential paths."
        ),
        "brute_complexity": ("O(2^{m+n} * (m+n))", "O(m+n)"),
        "optimal": (
            "State: need[c] after processing cell (r, c) is the min HP you must have BEFORE entering "
            "that cell in order to reach the princess. "
            "Transition: required = min(need_down, need_right) - dungeon[r][c], then max(1, required). "
            "If the cell is a big orb, required clamps to 1: you never enter with 0 or negative HP. "
            "Base: a sentinel of 1 'after' the princess (need[cols-1]=1 below the last row) so the "
            "princess cell itself uses max(1, 1 - dungeon[last]). Right/bottom padding is inf so "
            "the last row/column only look at the legal neighbor. "
            "Order: bottom-right to top-left. Space: one row plus a right sentinel."
        ),
        "why": (
            "The constraint is a floor at 1 on every prefix of a path. Working backward converts "
            "that into a local rule: given how much HP the next cell demands, this cell must supply "
            "the difference, but never asks you to start at 0. Forward totals mix 'how bad it got' "
            "with 'how much you gained later' and pick the wrong path. The DAG still has only two "
            "exits per cell, so min of the two future demands is exact."
        ),
        "walkthrough": (
            "dungeon=[[-2, -3], [1, -5]]. Princess -5 needs max(1, 1-(-5))=6 on entry. "
            "Cell 1: -3 needs max(1, 6-(-3))=9. Cell 1,0: 1 needs max(1, 6-1)=5. "
            "Start -2 needs max(1, min(9, 5)-(-2))=7. "
            "Start 7: 5 after first cell, go down to 6, then -5 to 1. Going right first dies."
        ),
        "complexity": ("O(m*n)", "O(n)"),
        "edges": [
            "Single cell: max(1, 1 - dungeon[0][0]).",
            "All positive orbs: answer 1 (you can enter everywhere with 1 and never drop below 1).",
            "A lethal cell in the only corridor forces a large start HP.",
        ],
        "mistakes": [
            "Running ordinary min-path-sum from the start (ignores the floor-at-1 constraint).",
            "Allowing HP 0; the knight dies at 0.",
            "Filling top-left first so future demands are unknown.",
        ],
        "takeaway": (
            "Dungeon HP is backward DP: need = max(1, next_need - cell), start from the princess."
        ),
    },
    265: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])
        dp = [[0] * (cols + 1) for _ in range(rows + 1)]
        best_side = 0
        for r in range(1, rows + 1):
            for c in range(1, cols + 1):
                if matrix[r - 1][c - 1] == "1":
                    dp[r][c] = 1 + min(dp[r - 1][c], dp[r][c - 1], dp[r - 1][c - 1])
                    if dp[r][c] > best_side:
                        best_side = dp[r][c]
        return best_side * best_side
""",
        "plain": (
            "In a binary matrix of characters '0' and '1', find the largest axis-aligned square of "
            "all ones and return its area (side squared), or 0 if there is no 1."
        ),
        "pattern": (
            "Grid DP on side length, not area. dp[r][c] is the largest square whose bottom-right "
            "corner is (r-1, c-1). A square of side k needs the three neighboring squares of side k-1."
        ),
        "brute": (
            "For every cell as top-left, try increasing side length while the new row and column are all 1s. "
            "O((mn)^2) in the worst case."
        ),
        "brute_complexity": ("O(m*n*min(m,n)^2)", "O(1)"),
        "optimal": (
            "State: dp[r][c] = side length of the largest all-1s square ending at matrix[r-1][c-1]. "
            "Transition: if the cell is '1', dp = 1 + min(up, left, up-left); if '0', dp = 0. "
            "Base: extra 0 row and column so the min formula has no bounds checks. "
            "Order: top to bottom, left to right. Track max side, return side*side. "
            "Space: one rolling row plus a saved diagonal."
        ),
        "why": (
            "A k by k square of 1s is a 1 at the bottom-right plus three overlapping (k-1) squares "
            "occupying the up, left, and up-left blocks. The smallest of those three sides is the "
            "bottleneck; adding 1 grows the square by one layer. A 0 anywhere as bottom-right kills it."
        ),
        "walkthrough": (
            "matrix [['0','1','1'], ['1','1','1'], ['1','1','0']]. "
            "First 1s get side 1. At (1,1) (0-index) min(1,1,0)+1=1. "
            "At (1,2): min(1,1,1)+1=2. At (2,1): min(1,1,1)+1=2. At (2,2): cell is 0. "
            "Best side 2, area 4."
        ),
        "complexity": ("O(m*n)", "O(m*n)"),
        "edges": [
            "All zeros: 0.",
            "A single 1: area 1.",
            "A whole matrix of 1s: area m*n if square, else min(m,n)^2.",
        ],
        "mistakes": [
            "Storing area in dp instead of side, then taking min of areas (wrong units).",
            "Returning the side instead of the area.",
            "Using max of the three neighbors instead of min.",
        ],
        "takeaway": (
            "Maximal square: dp side = 1 + min(up, left, diagonal) on a '1'."
        ),
        "alternatives": (
            "One array: keep prev_diag, overwrite dp[c] as you scan the row. Time O(mn), space O(n)."
        ),
    },
    266: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows = len(matrix)
        cols = len(matrix[0])
        memo = [[0] * cols for _ in range(rows)]
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

        def dfs(row: int, col: int) -> int:
            if memo[row][col] != 0:
                return memo[row][col]
            longest = 1
            here = matrix[row][col]
            for d_row, d_col in directions:
                next_row = row + d_row
                next_col = col + d_col
                if (
                    0 <= next_row < rows
                    and 0 <= next_col < cols
                    and matrix[next_row][next_col] > here
                ):
                    candidate = 1 + dfs(next_row, next_col)
                    if candidate > longest:
                        longest = candidate
            memo[row][col] = longest
            return longest

        answer = 1
        for r in range(rows):
            for c in range(cols):
                length = dfs(r, c)
                if length > answer:
                    answer = length
        return answer
""",
        "plain": (
            "From any cell you may step to a 4-neighbor that is strictly greater. Paths never need "
            "to be contiguous in value, only increasing. Return the longest such path length in cells."
        ),
        "pattern": (
            "DAG DP on the matrix graph. Edges point from smaller to larger, so the graph is acyclic. "
            "Memoized DFS computes the longest chain from each cell once."
        ),
        "brute": (
            "DFS from every cell without memo, exploring all increasing walks. Exponential on grids "
            "with many increasing chains."
        ),
        "brute_complexity": ("O(4^{m*n})", "O(m*n)"),
        "optimal": (
            "State: memo[r][c] = longest increasing path starting at (r, c). "
            "Transition: 1 + max(dfs of neighbors with strictly larger value), or 1 if none. "
            "Base: a local maximum has length 1. "
            "Order: recursion follows increasing values, so it bottoms out at peaks; memo fills on the way back. "
            "Start DFS from every cell, take the global max. Space O(mn) memo plus recursion depth O(mn) worst."
        ),
        "why": (
            "Strict increase forbids cycles, so each cell's longest path is a well-defined maximum "
            "over a finite DAG. Memoization means each cell's adjacency list is processed once. "
            "You cannot iterate cells in arbitrary row-major order unless you sort by value first; "
            "DFS lets the data order itself."
        ),
        "walkthrough": (
            "matrix=[[1, 2], [4, 3]]. "
            "From 3 you can still step left into 4 because 4 > 3, so 1-2-3-4 is a 4-cell increasing path. "
            "From 1 the other branch 1-4 has length 2. memo[0][0] becomes 4. Answer 4."
        ),
        "complexity": ("O(m*n)", "O(m*n)"),
        "edges": [
            "All equal values: no edges, answer 1.",
            "Strictly increasing rows: the longest row (or a snake if columns also increase).",
            "1x1: 1.",
        ],
        "mistakes": [
            "Allowing >= instead of > (creates cycles / infinite recursion).",
            "Skipping memo, which times out on large increasing regions.",
            "4-direction vs 8-direction; only orthogonal neighbors count.",
        ],
        "takeaway": (
            "Longest increasing path is DAG longest-path: DFS + memo on strictly greater neighbors."
        ),
        "alternatives": (
            "Kahn-style: process cells in increasing-value order, relax dp[neighbor] = max(dp[neighbor], dp[cell]+1). "
            "Same O(mn) after sorting or a bucket by value."
        ),
    },
    267: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = piles[i]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                take_left = piles[i] - dp[i + 1][j]
                take_right = piles[j] - dp[i][j - 1]
                dp[i][j] = take_left if take_left > take_right else take_right
        return dp[0][n - 1] > 0
""",
        "plain": (
            "Even number of stone piles in a row. Alice and Bob take turns removing a pile from "
            "either end. Alice starts. Both play optimally. Return whether Alice gets strictly more stones."
        ),
        "pattern": (
            "Interval game DP. dp[i][j] is the extra stones the player about to move can force "
            "over the opponent on piles[i..j]. Taking an end flips the sign of the leftover interval."
        ),
        "brute": (
            "Recurse both ends at every turn. Exponential. With memo on (i, j, whose turn) it is O(n^2)."
        ),
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": (
            "State: dp[i][j] = maximum score difference (current player minus opponent) on the "
            "closed interval i..j. "
            "Transition: dp[i][j] = max(piles[i] - dp[i+1][j], piles[j] - dp[i][j-1]). "
            "The subtraction is the opponent becoming the 'current' player on the leftover interval. "
            "Base: dp[i][i] = piles[i] (take the only pile). "
            "Order: increasing interval length. Alice wins if dp[0][n-1] > 0. "
            "On this specific problem piles.length is even and Alice can always pick the better "
            "of the two colorings (odd vs even indices), so the DP always returns True; we still "
            "compute it because the same table is the template for Stone Game II/III."
        ),
        "why": (
            "The position is fully described by the remaining interval and whose turn it is. "
            "Encoding 'whose turn' as a sign flip (minus the opponent's best difference) keeps one "
            "table. Because Alice can always answer so that she takes all of the richer checkerboard "
            "color (every other pile), her difference is positive whenever totals are not equal; "
            "the constraints make a tie impossible in spirit of the problem, and the DP confirms "
            "a positive difference. Implementing the table teaches the interval recurrence used later."
        ),
        "walkthrough": (
            "piles=[3, 9, 1, 2]. "
            "Length 1: [3, 9, 1, 2]. "
            "Length 2: 3 vs 9 -> 6; 9 vs 1 -> 8; 1 vs 2 -> 1. "
            "Length 3: for [3,9,1], max(3-8, 1-6)=max(-5,-5)=-5; similar for [9,1,2]. "
            "Full: max(3 - dp[1][3], 2 - dp[0][2]). Alice takes 2 then can answer toward 9; "
            "difference is positive, return True. (Alice 9+2=11, Bob 3+1=4.)"
        ),
        "complexity": ("O(n^2)", "O(n^2)"),
        "edges": [
            "Two piles: Alice takes the larger, always wins unless equal (still >=, problem asks strictly more; equal would be False, but equal pair is rare under the 'Alice wins' folklore).",
            "All piles equal: difference 0, DP returns False; the famous 'always True' shortcut assumes Alice can force a strict win, which fails on a total tie.",
        ],
        "mistakes": [
            "Returning True blindly without noticing equal piles make a draw.",
            "Filling dp[i][j] as a sum instead of a difference, then comparing to total/2 with an off-by-one on whose stones.",
            "Using the wrong opponent interval (i+1, j-1) as if both ends were taken in one turn.",
        ],
        "takeaway": (
            "Stone Game interval DP: difference = max(end - opponent_difference on the rest)."
        ),
        "alternatives": (
            "Shortcut return True is accepted on LeetCode for the original constraints (Alice always "
            "has a strictly winning strategy on even-length strictly-positive piles that are not a "
            "total-tie odd/even split). Prefer the DP in interviews so you can extend it."
        ),
    },
    268: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        n = len(piles)
        suffix = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + piles[i]
        memo = [[-1] * (n + 1) for _ in range(n)]

        def best(index: int, m: int) -> int:
            if index >= n:
                return 0
            if 2 * m >= n - index:
                return suffix[index]
            if memo[index][m] != -1:
                return memo[index][m]
            opponent_best = suffix[index]
            for x in range(1, 2 * m + 1):
                take = best(index + x, m if m > x else x)
                if take < opponent_best:
                    opponent_best = take
            memo[index][m] = suffix[index] - opponent_best
            return memo[index][m]

        return best(0, 1)
""",
        "plain": (
            "Piles in a row, taken from the left prefix only. Start with M=1. On a turn you take "
            "the first X piles where 1 <= X <= 2M, then M becomes max(M, X). Both play optimally. "
            "Return how many stones Alice (first) gets."
        ),
        "pattern": (
            "Game DP on (index, M) with suffix sums. The current player maximizes their stones, "
            "which equals remaining_suffix minus the opponent's best from the resulting state."
        ),
        "brute": (
            "Recurse every legal X at every (index, M). Branching factor 2M, exponential without memo."
        ),
        "brute_complexity": ("O(n * 2^n)", "O(n)"),
        "optimal": (
            "Precompute suffix[i] = piles[i] + ... + piles[n-1] (stones left if we start at i). "
            "State: best(i, M) = stones the player to move can obtain from piles[i:] with parameter M. "
            "Transition: for X in 1..2M, opponent = best(i+X, max(M, X)); we get suffix[i] - opponent; "
            "take the X that maximizes our stones (equivalently minimizes opponent). "
            "Base: if 2M >= remaining piles, take them all (suffix[i]). If i>=n, 0. "
            "Order: memoized recursion; dependencies go to larger i. Alice's answer is best(0, 1). "
            "Space: O(n^2) states because M never exceeds n."
        ),
        "why": (
            "The remaining piles are always a suffix, and M is a small integer, so (i, M) is a full "
            "description. Stones are zero-sum on the leftover suffix: maximizing self is minimizing "
            "the opponent's best(i', M'). When 2M covers the suffix, greedily taking everything is "
            "forced-optimal because the opponent would never get another turn."
        ),
        "walkthrough": (
            "piles=[2, 7, 9, 4], suffix=[22, 20, 13, 4, 0]. "
            "Alice M=1, X=1 or 2. "
            "X=2: Bob faces [9, 4] with M=2, 2M>=2 so Bob takes 13, Alice 22-13=9. "
            "X=1: Bob faces [7,9,4] M=1 and can take two piles for 16, Alice would get 6. "
            "Alice chooses X=2 and scores 9."
        ),
        "complexity": ("O(n^3)", "O(n^2)"),
        "edges": [
            "One pile: Alice takes it (2M>=1).",
            "M grows quickly; after a large X the rest is often taken in one gulp.",
        ],
        "mistakes": [
            "Letting X run past the remaining piles without a cap (harmless if you suffix-check, harmful if you index off the end).",
            "Returning the difference instead of Alice's raw stone count.",
            "Forgetting to update M to max(M, X).",
        ],
        "takeaway": (
            "Stone Game II: memo(i, M), take X in 1..2M, score = suffix[i] - opponent(i+X, max(M,X))."
        ),
    },
    269: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        best = [[0] * (n + 1) for _ in range(m + 1)]
        for binary in strs:
            zeros = binary.count("0")
            ones = binary.count("1")
            for z in range(m, zeros - 1, -1):
                for o in range(n, ones - 1, -1):
                    candidate = 1 + best[z - zeros][o - ones]
                    if candidate > best[z][o]:
                        best[z][o] = candidate
        return best[m][n]
""",
        "plain": (
            "You have a list of binary strings and budgets m zeros and n ones. Choose the largest "
            "subset of strings whose total '0' count is <= m and total '1' count is <= n."
        ),
        "pattern": (
            "0/1 knapsack with two capacities. Each string is an item with weight (zeros, ones) and "
            "value 1. Roll both dimensions backward so a string is used at most once."
        ),
        "brute": (
            "Try include/exclude each string, prune when budgets go negative. 2^len(strs)."
        ),
        "brute_complexity": ("O(2^{len(strs)})", "O(len(strs))"),
        "optimal": (
            "State: best[z][o] = largest subset size using at most z zeros and o ones from strings "
            "processed so far. "
            "Transition: for each string with (zeros, ones), for z from m down to zeros, o from n "
            "down to ones: best[z][o] = max(best[z][o], 1 + best[z-zeros][o-ones]). "
            "Base: all zeros. Order: items outer, both capacities descending. "
            "Space: O(m*n) after dropping the item index."
        ),
        "why": (
            "Each string is taken or not, like a 0/1 item. Two independent weight axes (zeros and "
            "ones) just make the knapsack table 2-D. Descending loops freeze the 'without this "
            "string' values so we cannot pick the same string twice in one round."
        ),
        "walkthrough": (
            "strs=['10', '0', '1'], m=1, n=1. "
            "'10' fills best[1][1]=1. "
            "'0' sets best[1][0]=1, best[1][1] stays 1. "
            "'1' sets best[1][1] = max(1, 1+best[1][0]) = 2. "
            "Answer 2 (take '0' and '1', not the combined '10')."
        ),
        "complexity": ("O(len(strs)*m*n)", "O(m*n)"),
        "edges": [
            "A string that needs more than m zeros or n ones is skipped by the loop bounds.",
            "m=0 and n=0: only empty strings (none here) would count; answer 0 for nonempty bits.",
            "All strings identical: you still cannot exceed the budgets.",
        ],
        "mistakes": [
            "Iterating z and o upward, which reuses a string like unbounded knapsack.",
            "Counting characters once globally instead of per string.",
            "Maximizing total characters instead of number of strings.",
        ],
        "takeaway": (
            "Ones and zeroes: 0/1 knapsack on two budgets, both loops run backward."
        ),
    },
    270: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: List[int], profit: List[int]) -> int:
        mod = 10**9 + 7
        schemes = [[0] * (minProfit + 1) for _ in range(n + 1)]
        schemes[0][0] = 1
        for members_needed, crime_profit in zip(group, profit):
            updated = [row[:] for row in schemes]
            for members in range(members_needed, n + 1):
                for prev_profit in range(minProfit + 1):
                    new_profit = prev_profit + crime_profit
                    if new_profit > minProfit:
                        new_profit = minProfit
                    add = schemes[members - members_needed][prev_profit]
                    updated[members][new_profit] = (updated[members][new_profit] + add) % mod
            schemes = updated
        total = 0
        for members in range(n + 1):
            total = (total + schemes[members][minProfit]) % mod
        return total
""",
        "plain": (
            "There are several crimes. Crime i needs group[i] members and yields profit[i]. "
            "You have n members total; each member is used in at most one crime of a scheme. "
            "A scheme is any subset of crimes (including none) whose profits sum to at least "
            "minProfit and whose members sum to at most n. Count schemes modulo 10^9+7."
        ),
        "pattern": (
            "0/1 knapsack with two coupled capacities: members used and profit earned. Profit is "
            "capped at minProfit because anything at or above is already 'good enough' and we only "
            "need the count. Rolling the crime index keeps a 2-D table (members, capped_profit)."
        ),
        "brute": (
            "For each crime include/exclude, track leftover members and profit. 2^{number of crimes}."
        ),
        "brute_complexity": ("O(2^{len(group)})", "O(len(group))"),
        "optimal": (
            "3-D picture: dp[k][members][p] = ways using a subset of the first k crimes, exactly "
            "'members' people, and profit min(actual, minProfit) = p. "
            "Transition: skip crime k (copy) or take it if members>=group[k], adding into "
            "p' = min(minProfit, p + profit[k]). "
            "Base: dp[0][0][0] = 1 (empty scheme). "
            "Order: crimes as stages; for a rolling implementation copy the table (or iterate "
            "members descending) so each crime is 0/1. "
            "Answer: sum_members dp[len][members][minProfit] mod 10^9+7. "
            "Capping profit collapses every profitable total into one bucket so the p dimension "
            "stays minProfit+1 instead of sum(profit)."
        ),
        "why": (
            "Subsets of crimes are 0/1 items. Two resource axes (people, profit) are independent "
            "weights. Once profit hits minProfit, extra profit does not change 'is profitable', so "
            "those states may merge; that is why we clamp. The empty subset is counted when "
            "minProfit==0 because base state (0 members, 0 profit) already sits in the capped bucket. "
            "Copying the table before applying a crime is the safest 0/1 update: every addition "
            "reads the pre-crime counts only."
        ),
        "walkthrough": (
            "n=4, minProfit=2, group=[2, 2], profit=[1, 3]. "
            "Start schemes[0][0]=1. "
            "Crime A (2 people, profit 1): writes schemes[2][1]=1 (subset {A}). "
            "Crime B (2 people, profit 3): from empty, {B} lands in schemes[2][2]; from {A}, "
            "{A,B} lands in schemes[4][2]. "
            "Sum at profit bucket 2: 1+1=2. Empty and {A} stay at profit 0 and 1, not counted."
        ),
        "complexity": ("O(len(group) * n * minProfit)", "O(n * minProfit)"),
        "edges": [
            "minProfit 0: include the empty scheme; answer is all subsets that fit in n members.",
            "A crime needing more than n people is never taken.",
            "Zero-profit crimes still consume members and multiply subset counts.",
            "Need modulo at every addition; the count can exceed 32-bit.",
        ],
        "mistakes": [
            "Not capping profit, then either TLE on a huge third dimension or missing states.",
            "Unbounded update (iterating members upward in place) so one crime is used twice.",
            "Forgetting mod 10**9+7.",
            "Only looking at schemes[n][minProfit] instead of summing every member count 0..n.",
            "Excluding the empty scheme when minProfit is 0.",
        ],
        "takeaway": (
            "Profitable schemes: 0/1 knapsack on (members, profit capped at minProfit), then sum the cap bucket."
        ),
        "alternatives": (
            "In-place reverse loops on members (and on profit if source and dest share a row) avoid "
            "the extra copy. 3-D array dp[k][members][p] is the clearest interview drawing before compressing k."
        ),
    },
}
