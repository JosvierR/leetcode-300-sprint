"""Content for sprints 206-225."""

PROBLEMS = {
    206: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        answers: List[List[int]] = []
        path: List[int] = []
        n = len(nums)

        def backtrack(start: int) -> None:
            answers.append(path[:])
            for i in range(start, n):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return answers
""",
        "plain": """Return every subset of a distinct-integer array, including the empty set and the full array. Order of subsets does not matter; each subset should appear once.""",
        "pattern": """Backtracking over a decision tree. At each node the path is one subset. The choice is 'take nums[i] into the path'. The constraint is that i only moves forward, so each element is considered once and order inside a subset is fixed by index. Recurse with a later start index, then undo the append so sibling branches see the old path.""",
        "brute": """For every mask from 0 to 2^n - 1, build the subset of bits that are on. That enumerates the power set but hides the tree structure interviewers want you to narrate, and it does not generalize as cleanly to 'skip duplicates' or 'reuse this value'.""",
        "brute_complexity": ("O(n * 2^n)", "O(n)"),
        "optimal": """Start with path = []. Record a copy of path at every node, because every prefix is a valid subset. Then loop i from start to n-1: append nums[i], recurse with start = i+1, pop. That is the loop-from-start tree. The include/skip tree is equivalent: at index i either skip and go to i+1, or include, recurse, and undo.""",
        "why": """Forward-only start indexes partition the remaining elements so each subset is generated along exactly one increasing-index path. Recording at every node, not only at the leaves, is what includes proper prefixes. Undo restores the shared path so the next sibling can make a different choice.""",
        "walkthrough": """nums = [4, 9], start at path [].

- Record []. Loop i=0, choose 4. path=[4]. Recurse start=1.
  - Record [4]. Loop i=1, choose 9. path=[4,9]. Recurse start=2.
    - Record [4,9]. Loop empty. Undo 9. path=[4].
  - Undo 4. path=[].
- Loop i=1, choose 9. path=[9]. Recurse start=2.
  - Record [9]. Undo 9.

Answers: [], [4], [4,9], [9]. The tree had a choice (which next index), a constraint (i >= start), recurse, then undo.""",
        "complexity": ("O(n * 2^n)", "O(n)"),
        "edges": [
            "Empty input yields one subset: the empty list.",
            "A single element yields [] and [x].",
            "n at the upper limit still fits 2^n leaves; copying each path is the time bottleneck.",
        ],
        "mistakes": [
            "Appending path itself instead of path[:], so later pops mutate answers already stored.",
            "Recording only when start == n, which drops every proper prefix if you also require a full walk.",
            "Looping from 0 every time, which repeats subsets as permutations.",
        ],
        "takeaway": """Subsets: record at every node, loop from start, recurse, undo. Include/skip is the same tree with a binary choice per index.""",
        "alternatives": """Include/skip: at index i, first recurse without nums[i], then append, recurse, pop. Leaves of this binary tree are the 2^n subsets. Same complexity. Prefer loop-from-start when the next problems need 'reuse this index' vs 'move to i+1'.""",
    },
    207: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        answers: List[List[int]] = []
        path: List[int] = []
        n = len(candidates)

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                answers.append(path[:])
                return
            for i in range(start, n):
                value = candidates[i]
                if value > remaining:
                    break
                path.append(value)
                backtrack(i, remaining - value)
                path.pop()

        backtrack(0, target)
        return answers
""",
        "plain": """Pick any number of values from candidates so they add to target. The same candidate may be used again. Two lists that differ only by order are the same combination.""",
        "pattern": """Combination backtracking with reuse. Choice: take candidates[i]. Constraint: remaining >= value, and i never decreases, so combinations stay sorted. Recurse with the same i (reuse allowed). Undo the append. Sorting lets you break once value exceeds remaining.""",
        "brute": """Recurse with an unlimited nested loop or generate all lists of length up to target/min(candidates) and test the sum. You will emit permutations of the same combination unless you force a nondecreasing order.""",
        "brute_complexity": ("O(n^{T/m})", "O(T/m)"),
        "optimal": """Sort candidates. DFS with start index and remaining sum. At remaining == 0, copy the path. For i from start onward, skip the rest of the loop when candidates[i] > remaining. Append, recurse with start = i (not i+1), pop. Using i rather than i+1 is the reuse rule.""",
        "why": """Keeping start at i means the next pick is >= the current value, so each multiset is built in nondecreasing order once. Remaining is the exact budget left on this branch; hitting zero is a complete combination, going negative is pruned by the sorted break.""",
        "walkthrough": """candidates = [2, 3, 4], target = 6.

- Choose 2, remaining 4, still allowed to pick from index of 2.
  - 2 again, remaining 2. Another 2, remaining 0 -> [2,2,2]. Undo. Next 3 > 2 remaining, break.
  - From remaining 4 after one 2: 3 -> remaining 1, nothing fits. 4 -> remaining 0 -> [2,4].
- Choose 3 first, remaining 3. Reuse 3 -> [3,3]. 4 > 3, stop.
- Choose 4 first, remaining 2. Next values are 4+ only, all too big.

Answers: [2,2,2], [2,4], [3,3]. Looping from i+1 would have forbidden [2,2,2] and [3,3].""",
        "complexity": ("O(n^{T/m})", "O(T/m)"),
        "edges": [
            "A candidate equal to target is a one-element answer.",
            "All candidates larger than target yield [].",
            "target 0 is not given on LeetCode; remaining == 0 is the success check, not a starting call.",
        ],
        "mistakes": [
            "Recursing with i+1, which forbids reusing a candidate.",
            "Recursing from 0 every time, which reports [2,4] and [4,2] as different.",
            "Forgetting to sort, then missing the early break when value > remaining.",
        ],
        "takeaway": """Combination sum reuses a value by looping from i, not i+1; order is frozen by the start index.""",
    },
    208: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        used = [False] * n
        path: List[int] = []
        answers: List[List[int]] = []

        def backtrack() -> None:
            if len(path) == n:
                answers.append(path[:])
                return
            for i, value in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(value)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return answers
""",
        "plain": """List every ordering of a distinct-integer array. Each permutation uses every element once.""",
        "pattern": """Permutation backtracking. The decision tree has n choices at the first position, n-1 at the second, and so on. Choice: pick an unused index. Constraint: used[i] is false. Recurse. Undo both the path append and the used flag.""",
        "brute": """Heap's algorithm or generating n nested loops still need a used set. The explicit used array is the interview form.""",
        "brute_complexity": ("O(n * n!)", "O(n)"),
        "optimal": """Keep a boolean used[i] and a path. When path has length n, copy it. Otherwise try every unused index: mark used, append, recurse, pop, unmark. Swapping nums[start] with later indexes is the in-place twin of the same tree.""",
        "why": """A permutation is a bijection from positions to elements. used[] enforces that bijection on the current branch. Undo is mandatory: the next sibling at this depth must see the element as available again.""",
        "walkthrough": """nums = [7, 8].

- Pick 7 (used[0]=True). Path [7].
  - Only 8 left. Path [7,8]. Record. Undo 8.
- Undo 7. Pick 8. Path [8].
  - Only 7 left. Path [8,7]. Record. Undo.

Two leaves: [7,8] and [8,7]. Depth is always n; unlike subsets you do not record internal nodes.""",
        "complexity": ("O(n * n!)", "O(n)"),
        "edges": [
            "n = 1 returns [[x]].",
            "n = 0 is not typical; an empty path of length 0 would record [[]] if you allowed it.",
        ],
        "mistakes": [
            "Forgetting to set used[i] back to False after the recursive call.",
            "Recording path without copying.",
            "Using a set of values instead of indexes, which breaks if the array later has duplicates (see Permutations II).",
        ],
        "takeaway": """Permutations pick unused indexes, recurse until the path is full, then undo used and the path.""",
        "alternatives": """In-place swap: at start, swap start with each i >= start, recurse start+1, swap back. No extra used array. Same n! tree.""",
    },
    209: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        answers: List[List[int]] = []
        path: List[int] = []
        n = len(nums)

        def backtrack(start: int) -> None:
            answers.append(path[:])
            for i in range(start, n):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return answers
""",
        "plain": """Same power set as Subsets, but the input may contain duplicates. Each unique multiset should appear once.""",
        "pattern": """Subset backtracking plus a same-depth skip. Sort first so duplicates sit together. Choice and undo are unchanged. Extra constraint: if i > start and nums[i] == nums[i-1], skip this i. That drops a sibling that would rebuild a subset already produced by taking the earlier copy.""",
        "brute": """Generate all 2^n subsets including duplicates, dump them into a set of tuples. Correct, extra log factors, and it does not teach the skip rule you need for Combination Sum II.""",
        "brute_complexity": ("O(n * 2^n)", "O(n * 2^n)"),
        "optimal": """Sort. Loop-from-start as in Subsets. Before choosing index i, if it is not the first index in this loop and it equals the previous value, continue. Recurse with i+1, then pop.""",
        "why": """After sorting, identical values form a block. Within one loop (one depth), taking the second 3 without having taken the first 3 as a later element of this same path would duplicate a subset that the first 3 already generated. Taking both 3s in sequence is still allowed because the second 3 is chosen in a nested call, where start has moved past the first.""",
        "walkthrough": """nums = [3, 3] after sort.

- Record []. Loop start=0.
  - i=0, take first 3. path=[3]. Record [3]. Nested loop start=1: take second 3. Record [3,3]. Undo.
  - i=1, i > start and nums[1]==nums[0], skip. That skipped a second copy of [3].

Answers: [], [3], [3,3]. Without the skip you would also record another [3] from taking only the second 3.""",
        "complexity": ("O(n * 2^n)", "O(n)"),
        "edges": [
            "All elements equal: answers are [], [x], [x,x], ... up to n copies.",
            "No duplicates: skip never fires and this is Subsets.",
            "Unsorted input would skip the wrong pairs; sort is required.",
        ],
        "mistakes": [
            "Skipping whenever nums[i]==nums[i-1] even when i == start, which removes [3,3] as well as the duplicate [3].",
            "Not sorting.",
            "Using a set of tuples instead of learning the i > start rule.",
        ],
        "takeaway": """Duplicates in subsets: sort, then skip equal siblings (i > start), not equal nested picks.""",
    },
    210: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        answers: List[List[int]] = []
        path: List[int] = []
        n = len(candidates)

        def backtrack(start: int, remaining: int) -> None:
            if remaining == 0:
                answers.append(path[:])
                return
            for i in range(start, n):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                value = candidates[i]
                if value > remaining:
                    break
                path.append(value)
                backtrack(i + 1, remaining - value)
                path.pop()

        backtrack(0, target)
        return answers
""",
        "plain": """Find unique combinations that sum to target. Each array index may be used at most once. Duplicate values in the input must not produce duplicate combinations.""",
        "pattern": """Combination Sum's tree with two extra constraints: recurse with i+1 (no reuse of an index), and skip equal siblings after sorting (same rule as Subsets II). Choice, remaining budget, recurse, undo still structure every frame.""",
        "brute": """Filter Combination Sum's output to combinations whose counts do not exceed frequencies, then unique them with a set. Slow and clumsy compared to building uniqueness into the tree.""",
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": """Sort. DFS with start and remaining. Success when remaining is 0. In the loop, skip i > start with the same value as i-1. Recurse i+1, pop. Break when value > remaining.""",
        "why": """i+1 consumes that copy of the number. The sibling skip consumes duplicate copies at the same depth so [1a, 2] and [1b, 2] collapse. Nested calls can still take a later equal value, which is how two 1s appear in one combination when the array actually has two 1s.""",
        "walkthrough": """candidates = [2, 3, 3, 5], target = 8, already sorted.

- 2, remaining 6. Next: 3 (first), remaining 3. Next: second 3, remaining 0 -> [2,3,3]. The later 5 is too big on other branches from 6: 3 then 5 = 8 without 2 is a different start.
- Skip the second 3 at the same depth as the first 3 when start is the loop that just finished using 2? After trying first 3 as the first pick: remaining 5, can take 5 -> [3,5]. Then the next sibling 3 is skipped (i > start, equal), avoiding a second [3,5]. Then 5 as first pick, remaining 3, nothing left that fits except a 3 that would be [5,3] in increasing order already recorded.

Answers include [2,3,3] and [3,5], each once.""",
        "complexity": ("O(2^n)", "O(n)"),
        "edges": [
            "All values larger than target: [].",
            "Many duplicates that still cannot reach target.",
            "A single combination that uses several equal values because those copies exist in the array.",
        ],
        "mistakes": [
            "Reusing an index (recurse i) like Combination Sum I.",
            "Skip rule written as i > 0 instead of i > start, which deletes needed repeated values.",
            "Not sorting before the equal-neighbor test.",
        ],
        "takeaway": """Combination Sum II: sort, skip equal siblings, recurse i+1 so each index is spent once.""",
    },
    211: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        def dfs(row: int, col: int, index: int) -> bool:
            if index == len(word):
                return True
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return False
            if board[row][col] != word[index]:
                return False
            saved = board[row][col]
            board[row][col] = "#"
            found = (
                dfs(row + 1, col, index + 1)
                or dfs(row - 1, col, index + 1)
                or dfs(row, col + 1, index + 1)
                or dfs(row, col - 1, index + 1)
            )
            board[row][col] = saved
            return found

        for row in range(rows):
            for col in range(cols):
                if dfs(row, col, 0):
                    return True
        return False
""",
        "plain": """Ask whether a word can be traced on a grid by stepping up, down, left, or right, using each cell at most once in that trace. Letters must match in order.""",
        "pattern": """DFS backtracking on a board. Choice: step to a neighbor. Constraint: in bounds, letter matches word[index], cell not already on this path. Recurse with index+1. Undo by restoring the cell. The visited mark is the path constraint; without undo, other branches could not reuse the cell.""",
        "brute": """Enumerate every walk of length len(word) from every start cell. Without pruning on letter mismatch you explode to 4^L walks per start.""",
        "brute_complexity": ("O(mn * 4^L)", "O(L)"),
        "optimal": """Try DFS from every cell as the start of word[0]. On a match, overwrite the cell with a sentinel, search four neighbors for the next character, then write the letter back. Return true on the first success so you do not keep searching after a hit.""",
        "why": """The sentinel is an in-place used flag for the current path only. Restoring it is the undo step; other starting positions and sibling directions must see the original letter. Matching by index means you never store the word prefix explicitly.""",
        "walkthrough": """board = [['c','a'], ['x','t']], word = 'cat'.

- Start (0,0): 'c' matches word[0]. Mark the cell '#'. Index 1 needs 'a'.
  - Right (0,1): 'a' matches. Mark. Index 2 needs 't'.
    - Down (1,1): 't' matches. Mark. Recurse with index 3 == len(word) -> True.

The path is c -> a -> t. Each mark is undone on the way back only if this start had failed; here we return True immediately. Start (1,1) 't' would fail on word[0]='c' in one check.""",
        "complexity": ("O(mn * 4^L)", "O(L)"),
        "edges": [
            "Word longer than the number of cells is false.",
            "Single-cell board that equals or disagrees with a one-letter word.",
            "The same letter appearing twice: visited prevents using one cell for both.",
            "Word that snakes through the whole board.",
        ],
        "mistakes": [
            "Not restoring the cell, so a later start cannot use it.",
            "Allowing diagonal steps.",
            "Using a global visited set that is never cleared between starting cells (if you forget to unmark, same bug as not restoring).",
        ],
        "takeaway": """Word Search marks a cell, DFS for the next letter, then unmarks. Undo is what makes the board reusable.""",
    },
    212: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        answers: List[List[str]] = []
        path: List[str] = []

        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        def backtrack(start: int) -> None:
            if start == n:
                answers.append(path[:])
                return
            for end in range(start, n):
                if is_palindrome(start, end):
                    path.append(s[start : end + 1])
                    backtrack(end + 1)
                    path.pop()

        backtrack(0)
        return answers
""",
        "plain": """Split a string into a list of substrings so that every piece is a palindrome. Return every such splitting, not just one.""",
        "pattern": """Partition backtracking. Choice: end index of the next piece. Constraint: s[start..end] is a palindrome. Recurse from end+1. Undo the piece. Success is start == n, meaning the pieces cover the string.""",
        "brute": """Generate every split of n-1 gaps (2^{n-1} partitions) and test each piece. The palindrome check as a constraint prunes most splits early.""",
        "brute_complexity": ("O(n * 2^n)", "O(n)"),
        "optimal": """From start, try every end >= start. If the slice is a palindrome, push it, recurse, pop. Two pointers implement the palindrome test. For n up to 16 this is enough; a DP table of palindrome[i][j] only removes a linear factor from the check.""",
        "why": """Any valid answer is a sequence of covering palindrome slices. Trying every palindrome prefix of the suffix start..n-1, then solving the rest, enumerates them without missing a cut or repeating a cut order.""",
        "walkthrough": """s = 'aba'.

- start 0, end 0: 'a' is a palindrome. Path ['a'].
  - start 1, end 1: 'b'. Path ['a','b'].
    - start 2: 'a'. Path ['a','b','a']. start=3, record.
  - start 1, end 2: 'ba' is not a palindrome.
- start 0, end 1: 'ab' not a palindrome.
- start 0, end 2: 'aba' is a palindrome. Path ['aba']. start=3, record.

Answers: [['a','b','a'], ['aba']].""",
        "complexity": ("O(n * 2^n)", "O(n)"),
        "edges": [
            "All distinct characters: only the split into single letters, each of which is a palindrome.",
            "A whole-string palindrome is always one of the answers.",
            "Empty string: one partition, the empty list of pieces (usually n >= 1).",
        ],
        "mistakes": [
            "Forgetting to copy path when start hits n.",
            "Checking palindrome on the whole string only, not on each candidate slice.",
            "Using end+1 as start but appending a slice that used a different range.",
        ],
        "takeaway": """Palindrome partitioning: every cut is a palindrome prefix of the remaining suffix, then recurse and undo.""",
        "alternatives": """Precompute pal[i][j] in O(n^2): pal[i][i]=True, expand around centers or fill by length. The backtrack then answers is_palindrome in O(1).""",
    },
    213: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        answers: List[str] = []
        path: List[str] = []

        def backtrack(index: int) -> None:
            if index == len(digits):
                answers.append("".join(path))
                return
            for letter in phone[digits[index]]:
                path.append(letter)
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return answers
""",
        "plain": """Map a string of digits 2-9 to every word you can type on a phone keypad, one letter per digit, in order.""",
        "pattern": """Cartesian-product backtracking. Choice: which letter for digits[index]. Constraint: the letter comes from that digit's map. Recurse to index+1. Undo the letter. No pruning beyond the map; every branch is valid.""",
        "brute": """Nested loops, one per digit, with a hardcoded maximum length. Backtracking is the same idea with a variable number of digits.""",
        "brute_complexity": ("O(4^n * n)", "O(n)"),
        "optimal": """If digits is empty, return []. Otherwise DFS: at index, loop letters for that digit, append, recurse, pop. Join the path at the leaf. Digit 7 and 9 have four letters, which is why the bound is 4^n.""",
        "why": """Each position is independent given the digit. The tree is a product of the letter lists. Undo lets a single path buffer generate the whole product.""",
        "walkthrough": """digits = '29'. 2 -> abc, 9 -> wxyz.

- 'a' then 'w'..'z' -> aw ax ay az
- 'b' then those four
- 'c' then those four

Twelve strings. Empty digits never enter the tree; returning [] (not ['']) is the usual spec.""",
        "complexity": ("O(4^n * n)", "O(n)"),
        "edges": [
            "Empty digits -> [].",
            "One digit -> its three or four letters as one-character strings.",
            "A mix of 7/9 (four letters) and 2-6/8 (three).",
        ],
        "mistakes": [
            "Including digit 0 or 1 in the map.",
            "Returning [''] for an empty input.",
            "Building strings with + at every step without a path list; still fine, but remember to pass a new string so siblings do not share mutations.",
        ],
        "takeaway": """Phone letters: one choice per digit from a fixed map, recurse to the next digit, undo.""",
    },
    214: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        boards: List[List[str]] = []
        queens = [-1] * n
        used_cols = set()
        used_diag = set()
        used_antidiag = set()

        def snapshot() -> List[str]:
            rows: List[str] = []
            for row in range(n):
                cells = ["."] * n
                cells[queens[row]] = "Q"
                rows.append("".join(cells))
            return rows

        def place(row: int) -> None:
            if row == n:
                boards.append(snapshot())
                return
            for col in range(n):
                diag = row - col
                antidiag = row + col
                if col in used_cols or diag in used_diag or antidiag in used_antidiag:
                    continue
                queens[row] = col
                used_cols.add(col)
                used_diag.add(diag)
                used_antidiag.add(antidiag)
                place(row + 1)
                used_cols.remove(col)
                used_diag.remove(diag)
                used_antidiag.remove(antidiag)

        place(0)
        return boards
""",
        "plain": """Place n queens on an n by n board so none share a row, column, or diagonal. Return every distinct board as a list of n strings, with 'Q' and '.'.""",
        "pattern": """Constraint backtracking. One queen per row, so the decision tree has depth n and branching on columns. Choice: column for this row. Constraint: column, (row-col) diagonal, and (row+col) antidiagonal are free. Recurse to row+1. Undo by removing those three marks. At depth n, serialize queens[] into strings.""",
        "brute": """Generate all ways to put n queens on n^2 squares and test attacks. n^n column tuples with a used-column check is already the search tree; the sets just make attacks O(1).""",
        "brute_complexity": ("O(n! * n)", "O(n)"),
        "optimal": """Row r tries each col. Skip if col, r-col, or r+col is taken. Record queens[r]=col, add the three keys, recurse, then remove the keys. When r hits n, build n strings from queens. Returning boards, not a count, is what this variant asks.""",
        "why": """Queens in the same column share col. Same / diagonal shares row-col. Same \\ diagonal shares row+col. Those three families cover every attacking line once you already put one queen per row. Sets make the constraint check and the undo symmetric add/remove.""",
        "walkthrough": """n = 4. Rows 0..3, columns 0..3.

Row 0, try col 0. Mark col 0, diag 0, antidiag 0.
Row 1: col 0 taken; col 1 has antidiag 2, free, but diag 0 is taken (1-1=0). col 2: diag -1, antidiag 3, free. Place.
Row 2: many attacks from (0,0) and (1,2). Continue until a complete placement, e.g. queens at (0,1), (1,3), (2,0), (3,2) which is one of the two n=4 solutions.

Each failed column is skipped by the three sets; after a dead end, remove those keys so the next column at this row is a clean choice. Two completed boards for n=4.""",
        "complexity": ("O(n! * n)", "O(n)"),
        "edges": [
            "n = 1 returns [['Q']].",
            "n = 2 and n = 3 return [].",
            "n = 4 has two solutions; larger n grows fast.",
        ],
        "mistakes": [
            "Using row+col for both diagonals, or row-col without noticing negatives are fine in a set.",
            "Returning a count instead of the string boards.",
            "Forgetting to undo a set, which blocks later rows permanently.",
            "Building the board strings in the wrong orientation (column-major).",
        ],
        "takeaway": """N-Queens: one queen per row, reject taken cols/diags/antidiags, recurse, undo, snapshot the board at depth n.""",
    },
    215: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def totalNQueens(self, n: int) -> int:
        used_cols = set()
        used_diag = set()
        used_antidiag = set()

        def place(row: int) -> int:
            if row == n:
                return 1
            total = 0
            for col in range(n):
                diag = row - col
                antidiag = row + col
                if col in used_cols or diag in used_diag or antidiag in used_antidiag:
                    continue
                used_cols.add(col)
                used_diag.add(diag)
                used_antidiag.add(antidiag)
                total += place(row + 1)
                used_cols.remove(col)
                used_diag.remove(diag)
                used_antidiag.remove(antidiag)
            return total

        return place(0)
""",
        "plain": """Same N-Queens placement rules, but return how many distinct solutions exist, not the boards themselves.""",
        "pattern": """Identical decision tree to N-Queens I: choice of column, three-set constraint, recurse, undo. The leaf returns 1 instead of a snapshot, and internal nodes sum those counts.""",
        "brute": """Call solveNQueens and take len(boards). Extra string building is wasted if you only need a number.""",
        "brute_complexity": ("O(n! * n)", "O(n)"),
        "optimal": """DFS the same col/diag/antidiag search. When row == n, return 1. Otherwise accumulate place(row+1) after each legal placement and undo. No queens[] array is required.""",
        "why": """Every complete legal placement is a leaf of the same tree. Counting leaves is enough; board geometry is already enforced by the sets.""",
        "walkthrough": """n = 1 -> 1. n = 2: row 0 col 0 blocks all of row 1; row 0 col 1 likewise. Count 0. n = 4: the same two placements as N-Queens I, so the search returns 2 without allocating strings.""",
        "complexity": ("O(n!)", "O(n)"),
        "edges": [
            "n = 1 is 1.",
            "n = 2 and 3 are 0.",
            "n = 8 is 92, a classic sanity check.",
        ],
        "mistakes": [
            "Keeping the board-building code and still getting a wrong count because of a snapshot bug.",
            "Not undoing sets, so the count is 0 or 1 incorrectly.",
            "Off-by-one on row == n vs row == n-1.",
        ],
        "takeaway": """N-Queens II is N-Queens I with a counter at the leaves instead of board strings.""",
    },
    216: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        answers: List[List[int]] = []
        path: List[int] = []

        def backtrack(start: int) -> None:
            if len(path) == k:
                answers.append(path[:])
                return
            need = k - len(path)
            last = n - need + 1
            for value in range(start, last + 1):
                path.append(value)
                backtrack(value + 1)
                path.pop()

        backtrack(1)
        return answers
""",
        "plain": """List every way to choose k distinct integers from 1..n. Order inside a combination does not matter.""",
        "pattern": """n-choose-k backtracking. Choice: next integer >= start. Constraint: remaining numbers must still be enough to finish k slots (prune the loop end). Recurse with value+1. Undo. Record only at length k, unlike Subsets which records every node.""",
        "brute": """Generate all subsets of 1..n and keep those of size k. That is 2^n instead of C(n,k).""",
        "brute_complexity": ("O(n * 2^n)", "O(k)"),
        "optimal": """DFS from start. When path has k numbers, copy it. Otherwise loop value from start to n-need+1, append, recurse value+1, pop. Numbers are 1-indexed; start begins at 1.""",
        "why": """Forward-only values make combinations unique. The last-index prune is valid because if you pick a number so large that fewer than `need` integers remain through n, that branch cannot reach size k.""",
        "walkthrough": """n = 4, k = 2. need starts at 2, last = 3, so the first pick is 1..3.

- 1, then 2,3,4 -> [1,2] [1,3] [1,4]
- 2, then 3,4 -> [2,3] [2,4]
- 3, then 4 -> [3,4]
- 4 is not a legal first pick because last=3.

Six combinations, C(4,2).""",
        "complexity": ("O(k * C(n,k))", "O(k)"),
        "edges": [
            "k = 1 returns [[1],[2],...,[n]].",
            "k = n returns [[1,2,...,n]].",
            "k = 0 is usually not asked; it would be [[]].",
        ],
        "mistakes": [
            "Starting the range at 0.",
            "Recording every prefix like Subsets.",
            "Looping through n without the need prune (still correct, just slower).",
        ],
        "takeaway": """Combinations are subsets of a fixed size: loop from start, stop at k, prune when too few numbers remain.""",
    },
    217: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        used = [False] * n
        path: List[int] = []
        answers: List[List[int]] = []

        def backtrack() -> None:
            if len(path) == n:
                answers.append(path[:])
                return
            for i, value in enumerate(nums):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(value)
                backtrack()
                path.pop()
                used[i] = False

        backtrack()
        return answers
""",
        "plain": """All unique permutations of an array that may contain duplicates. Do not emit the same sequence twice.""",
        "pattern": """Permutation tree plus a duplicate skip. Sort. Choice: unused index. Extra constraint: do not start a sibling with nums[i] if nums[i-1] is equal and still unused; that sibling would recreate a permutation already produced by picking the earlier copy first. Recurse, undo used and path.""",
        "brute": """Generate all n! permutations including duplicates, unique with a set of tuples. Wasteful when many values repeat.""",
        "brute_complexity": ("O(n * n!)", "O(n * n!)"),
        "optimal": """Sort, then the same used-array DFS as Permutations. Skip index i when it equals the previous value and i-1 is not on the current path. That forces equal values to be used in increasing index order.""",
        "why": """For a block of equal numbers, any permutation of their indexes looks the same in the output. Requiring that we pick the left copy before the right copy at the same depth (the unused previous-equal skip) leaves exactly one generating sequence per distinct output.""",
        "walkthrough": """nums = [2, 2, 3] after sort. Call the copies 2a, 2b, 3.

- First slot 2a. Second: 2b then 3 -> [2,2,3]; or 3 then 2b -> [2,3,2]. Skipping 2b as a first-slot sibling of 2a (because 2a unused) prevents a second [2,2,3] family.
- First slot 3. Then 2a then 2b -> [3,2,2].

Three unique permutations, not 3! = 6.""",
        "complexity": ("O(n * n!)", "O(n)"),
        "edges": [
            "All values equal: exactly one permutation.",
            "No duplicates: skip never fires.",
            "Two pairs of duplicates, e.g. [1,1,2,2].",
        ],
        "mistakes": [
            "Skipping whenever values are equal, even if the previous copy is already used, which deletes valid permutations that need both copies.",
            "Not sorting, so the neighbor test is meaningless.",
            "Using a set of values for used instead of indexes.",
        ],
        "takeaway": """Unique permutations: sort, skip an equal value when its previous copy is still unused.""",
    },
    218: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        n = len(s)
        answers: List[str] = []
        parts: List[str] = []

        def valid(piece: str) -> bool:
            if not piece:
                return False
            if piece[0] == "0":
                return piece == "0"
            return 0 <= int(piece) <= 255

        def backtrack(index: int) -> None:
            if len(parts) == 4:
                if index == n:
                    answers.append(".".join(parts))
                return
            remaining_slots = 4 - len(parts)
            leftover = n - index
            if leftover < remaining_slots or leftover > remaining_slots * 3:
                return
            for length in range(1, 4):
                if index + length > n:
                    break
                piece = s[index : index + length]
                if not valid(piece):
                    continue
                parts.append(piece)
                backtrack(index + length)
                parts.pop()

        backtrack(0)
        return answers
""",
        "plain": """Insert three dots into a digit string to form a valid IPv4 address: exactly four parts, each 1-3 digits, integer value 0 to 255, and no leading zero unless the part is exactly 0.""",
        "pattern": """Partition backtracking with a numeric constraint. Choice: take 1, 2, or 3 characters as the next part. Constraint: the slice is a legal octet, and after four parts you must have consumed the whole string. Recurse, undo. Length pruning: leftover digits must sit between remaining_slots and 3*remaining_slots.""",
        "brute": """Try every way to place three cuts. There are O(n^3) cut triples for n <= 12, then validate. Backtracking with early invalid octets is the same search with a clearer story.""",
        "brute_complexity": ("O(1)", "O(1)"),
        "optimal": """DFS with a parts list. If four parts are already chosen, accept only when index == n. Otherwise try lengths 1..3, validate the slice (leading-zero rule and 0..255), push, recurse, pop. Bound leftover digits against remaining slots so hopeless tails die immediately.""",
        "why": """An IP is a 4-partition of the string with a local validity predicate on each piece. Leading zeros are illegal because '01' is not a canonical octet; '0' itself is allowed. Consuming exactly n characters with exactly four pieces is the global constraint.""",
        "walkthrough": """s = '11011'.

- 1 | 1 | 0 | 11 -> 1.1.0.11 valid.
- 1 | 1 | 01 | 1 invalid (leading zero on 01).
- 1 | 10 | 1 | 1 -> 1.10.1.1 valid.
- 11 | 0 | 1 | 1 -> 11.0.1.1 valid.
- 11 | 0 | 11 would be three parts only.
- 110 as a first part: leftover 2 digits cannot fill 3 slots.

Three addresses. n is at most 12, so the 3^4 tree is tiny.""",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "Length < 4 or > 12 cannot form four 1-3 digit parts.",
            "A part '0' is legal; '00' and '01' are not.",
            "255 is legal; 256 is not.",
            "All zeros: '0.0.0.0' from '0000'.",
        ],
        "mistakes": [
            "Allowing leading zeros on multi-digit parts.",
            "Using int(piece) <= 255 but accepting '00' because int('00')==0.",
            "Returning a part count other than 4, or leftover unused digits.",
        ],
        "takeaway": """Restore IP: 1-3 digits per part, no leading zero unless the part is 0, value 0-255, exactly four parts covering the string.""",
    },
    219: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total = sum(nums)
        if k <= 0 or total % k != 0:
            return False
        target = total // k
        nums.sort(reverse=True)
        if nums[0] > target:
            return False
        n = len(nums)
        used = [False] * n

        def dfs(start: int, groups_left: int, remain: int) -> bool:
            if groups_left == 0:
                return True
            if remain == 0:
                return dfs(0, groups_left - 1, target)
            for i in range(start, n):
                if used[i] or nums[i] > remain:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                if dfs(i + 1, groups_left, remain - nums[i]):
                    return True
                used[i] = False
                if remain == target:
                    return False
            return False

        return dfs(0, k, target)
""",
        "plain": """Decide whether the array can be split into k subsets that all have the same sum. Every element goes into exactly one subset.""",
        "pattern": """Partition backtracking. Target is sum/k when that divides. Choice: put nums[i] into the subset currently being filled. Constraint: used[i] is false and nums[i] <= remain. Recurse with a smaller remain (or start a new group when remain hits 0). Undo used[i]. Sort descending and skip duplicate unused neighbors to prune a huge symmetric tree.""",
        "brute": """Try all k^n assignments of elements to buckets and check bucket sums. Impossible at n=16. Bitmask DP over used-subsets is the other polynomial-in-2^n option.""",
        "brute_complexity": ("O(k^n)", "O(n)"),
        "optimal": """Reject if sum is not divisible by k or the largest value exceeds target. Sort descending. DFS fills one group at a time: scan unused values from start, mark, recurse remain - nums[i], unmark. When remain is 0, start the next group from index 0. If you fail while remain still equals target (the first pick of a group), return False: that value cannot sit in any group. Skip unused duplicate neighbors.""",
        "why": """k equal sums exist only if each group hits target and the groups partition the array. Filling groups sequentially removes bucket-permutation symmetry. The 'fail on first pick of a group' prune is valid because groups are indistinguishable and this leftover value must belong somewhere. Duplicate skip is the Subsets II rule on a used array.""",
        "walkthrough": """nums = [4, 3, 2, 3, 2], k = 3. Sum 14, 14 % 3 != 0, false immediately.

nums = [4, 3, 1, 2, 2], k = 3. Sum 12, target 4. Sorted [4,3,2,2,1].

- First group: 4 fits exactly. remain 0, groups_left 2.
- Second group: 3 + 1. remain 0, groups_left 1.
- Third group: 2+2. Done.

If after taking 4 the remainder could not form two more 4s, we would return False without trying to start the first group with 3 instead: 4 has to live in some group of sum 4, so it must be a singleton.""",
        "complexity": ("O(k * 2^n)", "O(n)"),
        "edges": [
            "sum % k != 0 -> False.",
            "A single nums[i] > target -> False.",
            "k == 1 is always True for a non-empty array.",
            "Zeros: they fit any group; duplicate skip still matters.",
        ],
        "mistakes": [
            "Allowing the same index in two groups (forgetting used or the undo).",
            "Not sorting, so pruning never kicks in and the judge times out.",
            "Using Combination Sum reuse (i stays) which repeats indexes.",
        ],
        "takeaway": """K equal subsets: target = sum/k, fill one group at a time with used flags, prune with sort, duplicates, and failed first picks.""",
        "alternatives": """Bitmask DP: n <= 16. Let dfs(mask, remain) try each unused bit, reset remain to target when a group closes, memoize on mask. O(n * 2^n) time, O(2^n) space.""",
    },
    220: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total = sum(matchsticks)
        if total == 0 or total % 4 != 0:
            return False
        side = total // 4
        matchsticks.sort(reverse=True)
        if matchsticks[0] > side:
            return False
        n = len(matchsticks)
        used = [False] * n

        def dfs(start: int, sides_left: int, remain: int) -> bool:
            if sides_left == 0:
                return True
            if remain == 0:
                return dfs(0, sides_left - 1, side)
            for i in range(start, n):
                if used[i] or matchsticks[i] > remain:
                    continue
                if i > 0 and matchsticks[i] == matchsticks[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                if dfs(i + 1, sides_left, remain - matchsticks[i]):
                    return True
                used[i] = False
                if remain == side:
                    return False
            return False

        return dfs(0, 4, side)
""",
        "plain": """Given stick lengths, decide whether they can form a square: four sides, same length, each stick used once, sticks laid end to end along a side (no breaking).""",
        "pattern": """Partition to k equal subsets with k = 4. Same decision tree: choice of unused stick, constraint remain and used, recurse, undo. Target side is sum/4.""",
        "brute": """Assign each stick to one of four sides and check equality. 4^n with n up to 15 is too slow without pruning.""",
        "brute_complexity": ("O(4^n)", "O(n)"),
        "optimal": """If sum is not divisible by 4 or a stick is longer than sum/4, reject. Sort descending. DFS that completes four sides the same way as k-subset partition: fill current remain, then start the next side. Duplicate skip and 'failed first stick of a side' prune keep it fast enough.""",
        "why": """A square is four partitions of equal sum. Geometry other than the perimeter split (angles, 2D packing) is not part of this problem: only the four equal length groups matter.""",
        "walkthrough": """sticks = [1, 1, 1, 1, 2, 2, 2, 2]. Sum 12, side 3.

Sorted [2,2,2,2,1,1,1,1]. First side 2+1. Second 2+1. Third 2+1. Fourth 2+1. True.

sticks = [2, 2, 2, 2, 2, 2]. Sum 12, side 3. Every stick is 2. 2 < 3 but 2+2 = 4 > 3, so no side can be completed. DFS fails after trying 2 as the first stick of side 1 (remain stays 1, nothing fits) and the first-pick prune returns False.""",
        "complexity": ("O(4^n)", "O(n)"),
        "edges": [
            "Fewer than 4 sticks cannot form 4 nonempty sides if zeros are forbidden; zeros are rare in constraints.",
            "One stick longer than the side.",
            "Sum not divisible by 4.",
            "All sticks equal to the side: four sticks of the same length is True; six sticks of that length is False.",
        ],
        "mistakes": [
            "Checking only that the total is divisible by 4.",
            "Reusing a stick on two sides.",
            "Allowing a side to exceed `side` and hoping a later negative remain check saves you without a used flag.",
        ],
        "takeaway": """Matchsticks to square is k=4 subset partition: four equal sides, same DFS and pruning.""",
    },
    221: {
        "imports": "",
        "helpers": """class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
""",
        "code": """class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None

    def _walk(self, text: str):
        node = self.root
        for char in text:
            if char not in node.children:
                return None
            node = node.children[char]
        return node
""",
        "plain": """Implement a prefix tree that can insert a word, test whether a word was inserted, and test whether any inserted word starts with a given prefix.""",
        "pattern": """Trie: each edge is one character, each node is a prefix. A boolean is_end marks a complete word. Insert walks or creates children. Search is a walk that must finish on is_end. startsWith is the same walk without that flag.""",
        "brute": """Store words in a set. search is O(1) expected, but startsWith scans every word for the prefix, O(total characters) per query. The trie makes prefixes first-class.""",
        "brute_complexity": ("O(n * L) per startsWith", "O(n * L)"),
        "optimal": """Root is an empty node. insert: for each character, go to children[ch], creating a node if needed; set is_end on the last node. _walk follows children or returns None. search is _walk and is_end. startsWith is _walk is not None.""",
        "why": """All words that share a prefix share a path from the root. is_end distinguishes 'app' stored as a word from 'app' that exists only as a prefix of 'apple'. Children maps keep branching sparse for lowercase letters.""",
        "walkthrough": """insert('app'), insert('apple').

Root -a- p -p- (is_end True) -l- e (is_end True).

search('app') lands on the first is_end, True. search('appl') lands on l, is_end False. startsWith('appl') is True because the node exists. search('ap') is False. startsWith('ap') is True.""",
        "complexity": ("O(L) per operation", "O(total characters)"),
        "edges": [
            "Inserting the same word twice leaves is_end True.",
            "Empty string: insert sets is_end on the root; search('') is then True.",
            "Prefix that is not a word: startsWith True, search False.",
            "Character not in the map: walk returns None.",
        ],
        "mistakes": [
            "Storing the full word on every node along the path instead of a terminal flag.",
            "Using search for startsWith, which rejects a prefix that is not itself a word.",
            "Forgetting to create a child on insert, so later letters attach to the wrong node.",
        ],
        "takeaway": """A trie node is a prefix; is_end means 'this prefix is a word'. search needs the flag, startsWith only needs the path.""",
    },
    222: {
        "imports": "",
        "helpers": """class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
""",
        "code": """class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(index: int, node: TrieNode) -> bool:
            if index == len(word):
                return node.is_end
            char = word[index]
            if char == ".":
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True
                return False
            if char not in node.children:
                return False
            return dfs(index + 1, node.children[char])

        return dfs(0, self.root)
""",
        "plain": """A dictionary that adds whole words and searches them, where a query may contain '.' meaning any one letter.""",
        "pattern": """Trie plus DFS on wildcards. addWord is ordinary insert. On search, a letter follows one child; a dot is a choice over every child. Constraint: stay inside the trie. Recurse to the next index. No undo of the trie itself; branching is read-only.""",
        "brute": """Keep a list of words. For each query, scan every word with a linear match that treats '.' as a wildcard. Fine until the word list is huge; the trie prunes by prefix.""",
        "brute_complexity": ("O(n * L) per search", "O(n * L)"),
        "optimal": """Insert into a trie. search DFS: if the query is exhausted, return is_end. If the current char is '.', try every child. Otherwise take the one matching child or fail. Stop at the first True.""",
        "why": """A dot does not correspond to a stored edge label, so you must try all edges. The trie still rejects paths that die before the query ends. is_end at the last index is required so 'bad' does not match a query that only reached the prefix 'ba'.""",
        "walkthrough": """add 'bad', add 'dad'.

search('b.d'): b -> a -> d, is_end True.
search('.ad'): dot branches to b and d; both have child a then d.
search('b..'): b, then two dots walk a-d.
search('b.x'): after b and the first '.', no child x.
search('ba'): lands on a, is_end False.""",
        "complexity": ("O(26^d * L) worst-case search", "O(total characters)"),
        "edges": [
            "Query of all dots with length equal to a stored word.",
            "Query longer than any word: DFS runs out of children.",
            "addWord of a word that is a prefix of another: both is_end flags matter.",
        ],
        "mistakes": [
            "Treating '.' as a stored key in children instead of branching to all children.",
            "Returning True when the query ends even if is_end is False.",
            "Mutating the trie during search.",
        ],
        "takeaway": """Wildcard search walks a trie; '.' DFS over every child, a letter DFS over one child, success only on is_end.""",
    },
    223: {
        "imports": "from typing import List",
        "helpers": """class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None
""",
        "code": """class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word

        rows = len(board)
        cols = len(board[0])
        found: List[str] = []

        def dfs(row: int, col: int, parent: TrieNode) -> None:
            char = board[row][col]
            node = parent.children.get(char)
            if node is None:
                return
            if node.word is not None:
                found.append(node.word)
                node.word = None
            board[row][col] = "#"
            for delta_row, delta_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                next_row = row + delta_row
                next_col = col + delta_col
                if 0 <= next_row < rows and 0 <= next_col < cols and board[next_row][next_col] != "#":
                    dfs(next_row, next_col, node)
            board[row][col] = char
            if not node.children:
                parent.children.pop(char)

        for row in range(rows):
            for col in range(cols):
                dfs(row, col, root)
        return found
""",
        "plain": """Find which words from a list appear as paths on a letter board (4-direction, no reused cell on one path). Return the words that exist, each once.""",
        "pattern": """Board DFS guided by a trie of the dictionary. Choice: a neighbor cell. Constraint: the letter is a child of the current trie node, cell not on this path. Recurse from that child. Undo the board mark. Extra TLE guards: store the full word on the terminal node and set it to None after collecting so you do not report twice; if a node has no children left, pop it from the parent so later searches prune that dead suffix.""",
        "brute": """Run Word Search I for every word. That is |words| * mn * 4^L and will TLE on the hard tests. Sharing prefixes in a trie is the point.""",
        "brute_complexity": ("O(W * mn * 4^L)", "O(L)"),
        "optimal": """Build a trie, terminal nodes holding the word string. From every board cell, DFS while the trie has a matching child. On a terminal, append the word and clear node.word. Mark the cell '#', explore neighbors, restore the letter. After exploring, if the node has empty children, delete that character from the parent. That collapses finished branches and is what usually avoids TLE.""",
        "why": """The trie is an explicit prefix constraint: you never step to a board letter that no remaining word needs. Clearing word stops duplicate results when two paths spell the same string. Deleting empty nodes is sound because every word through that node is already found, so no future path needs it.""",
        "walkthrough": """board = [['c','a','t'], ['x','p','x']], words = ['ca', 'cap', 'cat'].

Trie: c-a (word 'ca') with children t ('cat') and p ('cap').

Start (0,0) 'c' to a at (0,1). node.word is 'ca': append it and set word to None so a later path cannot report 'ca' twice. From a the DFS tries down first: 'p' completes 'cap', that leaf is empty, pop 'p' from a. Then right 't' completes 'cat', pop 't'. After both children are gone, pop 'a' from 'c', then 'c' from the root.

Found: ca, cap, cat. Later starts see a trie that has already dropped finished words, which is the TLE defense.""",
        "complexity": ("O(mn * 4^L)", "O(total word characters)"),
        "edges": [
            "Duplicate words in the list: clearing node.word reports once.",
            "Overlapping words like 'ca' and 'cat': both terminals fire on the same path if you check word before recursing.",
            "Empty words list: [].",
            "Board letters that never appear in the trie: DFS returns immediately.",
        ],
        "mistakes": [
            "Not clearing the word after finding it, then TLE or duplicates.",
            "Not pruning empty trie nodes; the hard tests time out.",
            "Forgetting to restore the board cell.",
            "Running independent Word Search I per word.",
        ],
        "takeaway": """Word Search II: trie-guided DFS, mark the board, set word to None when found, and delete dead trie branches so you do not TLE.""",
    },
    224: {
        "imports": "from typing import List",
        "helpers": """class BitTrieNode:
    def __init__(self):
        self.children = [None, None]
""",
        "code": """class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        root = BitTrieNode()
        high_bit = 31

        def insert(value: int) -> None:
            node = root
            for shift in range(high_bit, -1, -1):
                bit = (value >> shift) & 1
                if node.children[bit] is None:
                    node.children[bit] = BitTrieNode()
                node = node.children[bit]

        def best_xor(value: int) -> int:
            node = root
            total = 0
            for shift in range(high_bit, -1, -1):
                bit = (value >> shift) & 1
                toggled = 1 - bit
                if node.children[toggled] is not None:
                    total |= 1 << shift
                    node = node.children[toggled]
                else:
                    node = node.children[bit]
            return total

        for value in nums:
            insert(value)
        answer = 0
        for value in nums:
            answer = max(answer, best_xor(value))
        return answer
""",
        "plain": """Pick two numbers (indexes may be equal in the usual statement, which only adds a 0 option) whose bitwise XOR is as large as possible.""",
        "pattern": """Bit trie from bit 31 down to bit 0. Insert every number as a 32-bit path. To maximize XOR with a query, at each bit prefer the opposite child if it exists; that greedy choice is optimal because higher bits outweigh all lower bits.""",
        "brute": """XOR every pair. O(n^2), too slow for n around 2e5.""",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": """Build a binary trie of all numbers, MSB first (31..0). For each number, walk the trie: at bit b, if the opposite bit child exists, set that bit in the candidate XOR and go there; else follow the same bit. Track the global max. Inserting all first, then querying all, is simple and correct.""",
        "why": """XOR is 1 when bits differ. The maximum XOR is the one that turns on the highest possible bits. Because bit 31 is worth more than the sum of bits 30..0, a locally greedy opposite-bit choice never needs to backtrack.""",
        "walkthrough": """nums = [5, 9]. 5 is ...0101, 9 is ...1001.

Insert both. Query 5: at the high zeros both go the same way. At bit 3, 5 has 0, opposite 1 exists (from 9), take it. Lower bits follow the remaining path along 9. Candidate XOR is 5^9 = 12. Query 9 vs 5 yields the same 12. Answer 12.

A lone number queries itself and yields 0.""",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Single element: 0.",
            "All zeros: 0.",
            "Values up to 2^31 - 1, so bit 31 must be part of the walk even if it is always 0.",
            "Two identical numbers: XOR 0, but a different pair may win.",
        ],
        "mistakes": [
            "Walking bits 0..31 (LSB first), which greedily optimizes the wrong end.",
            "Using a 31-bit loop that drops the high bit of large values if you started at 30 on a 32-bit max.",
            "Inserting after querying in a way that the first number never pairs (insert all, then query all, avoids this).",
        ],
        "takeaway": """Max XOR of two numbers: bit trie 31..0, at each bit take the opposite child when it exists.""",
        "alternatives": """Prefix-set method: from high bit to low, keep the prefix set of nums and test whether there exist two prefixes whose XOR matches the candidate with this bit on. Same greedy idea, O(n) per bit.""",
    },
    225: {
        "imports": "from typing import List",
        "helpers": """class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
""",
        "code": """class Solution:
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        root = TrieNode()
        for word in dictionary:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.is_end = True

        def shortest_root(word: str) -> str:
            node = root
            prefix: List[str] = []
            for char in word:
                if char not in node.children:
                    return word
                node = node.children[char]
                prefix.append(char)
                if node.is_end:
                    return "".join(prefix)
            return word

        return " ".join(shortest_root(token) for token in sentence.split())
""",
        "plain": """A sentence of space-separated words, plus a list of roots. Replace each word with the shortest root that is a prefix of it. If no root matches, leave the word alone.""",
        "pattern": """Trie of roots with is_end marking a complete root. For each sentence token, walk character by character and stop at the first is_end: that path is the shortest matching root because any other root prefix would have ended earlier.""",
        "brute": """For each token, test every dictionary word as a prefix and keep the shortest match. O(tokens * dict * length). Fine for tiny tests, not the intended structure.""",
        "brute_complexity": ("O(T * D * L)", "O(1)"),
        "optimal": """Insert every root into a trie. Split the sentence. For a token, walk the trie; if a child is missing, return the original token; if is_end fires, return the prefix built so far. Join tokens with spaces.""",
        "why": """The shortest root prefix is the first terminal you hit on the unique path that spells the word. Longer roots sit deeper, so continuing past the first is_end would pick a longer replacement, which the problem forbids.""",
        "walkthrough": """dictionary = ['un', 'unit'], sentence = 'the unused units'.

Trie: u-n (is_end) -i-t (is_end).

'the': no child t from root, stays 'the'.
'unused': u-n hits is_end, replace with 'un' (do not continue to 'unit').
'units': same, 'un'.

Result: 'the un un'.""",
        "complexity": ("O(total dict characters + sentence length)", "O(total dict characters)"),
        "edges": [
            "A word that equals a root: replaced by itself.",
            "Two roots where one is a prefix of the other: always take the shorter.",
            "No root matches: original word.",
            "Single-letter roots that swallow many words.",
        ],
        "mistakes": [
            "Continuing the walk to the longest root instead of stopping at the first is_end.",
            "Matching a root that is not a prefix (substring in the middle).",
            "Joining with the wrong separator or dropping words.",
        ],
        "takeaway": """Replace words: trie the roots, walk each token, stop at the first terminal so you get the shortest root.""",
    },
}
