"""Content for sprints 001-015."""

PROBLEMS = {
    1: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen: dict[int, int] = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        return []
""",
        "plain": "You are given an integer array and a target sum. Return the indices of two different positions whose values add to that target. Exactly one pair works, and you may not reuse the same index.",
        "pattern": "One-pass hash map of value to index. For the number at the current index, the other addend is fully determined: target minus the current value. If that complement was already seen, its stored index plus the current index is the answer. Otherwise store the current value so a later element can find it.",
        "brute": "Check every pair of distinct indices with nested loops and return the first pair whose values sum to the target. That is correct but quadratic, and it does extra work because each inner scan forgets everything already observed about the left prefix.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "Walk the array once. Keep a dictionary mapping each previously seen value to the index where it appeared. At index i with value x, look up target - x. If that key exists, return the stored index and i. If not, record x -> i and continue. Checking before inserting is what prevents using the same index twice, including the case where 2x equals the target and the value appears only once.",
        "why": "After processing the prefix nums[0..i-1], the map holds every value in that prefix and one index for each. The complementary partner of nums[i], if it exists at all in a valid pair involving i, must sit in that prefix: later elements have not been considered yet, and the problem guarantees a unique pair so you will hit it when the later of the two indices is visited. The map lookup is O(1) average, so the whole scan is linear.",
        "walkthrough": "nums = [8, 3, 5, 11], target = 14. Start with an empty map. Index 0 holds 8; complement 6 is absent, so store 8->0. Index 1 holds 3; complement 11 is absent, store 3->1. Index 2 holds 5; complement 9 is absent, store 5->2. Index 3 holds 11; complement 3 is already at index 1. Return [1, 3] because 3 + 11 = 14.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "The pair uses the first and last elements.",
            "Two identical values at different indices sum to the target, e.g. [4, 4] and target 8.",
            "Negative numbers and zeros; the complement formula still holds.",
            "The needed complement appears earlier as a duplicate-overwritten key: storing the latest index is fine because any valid pair is accepted.",
        ],
        "mistakes": [
            "Inserting the current value before looking up the complement, which can pair an index with itself when 2 * nums[i] == target.",
            "Returning the values instead of their indices.",
            "Building the full map first, then searching, which fails the same-index case unless you special-case it.",
            "Assuming the array is sorted and switching to two pointers without sorting (that would destroy original indices).",
        ],
        "takeaway": "When a second value is determined by the first, remember every earlier value in a hash map so the partner is an O(1) lookup instead of another scan.",
        "alternatives": "Sorting plus two pointers finds the two values in O(n log n) but loses original indices unless you store (value, index) pairs and sort those. A nested-loop scan is simpler to write under time pressure but will not pass large n.",
    },
    2: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen: set[int] = set()
        for value in nums:
            if value in seen:
                return True
            seen.add(value)
        return False
""",
        "plain": "Return true if any integer appears at least twice in the array, and false if every integer is unique.",
        "pattern": "Hash set membership. The set is the collection of values already visited. Seeing a value that is already in the set is proof of a duplicate; finishing the scan without a hit proves uniqueness.",
        "brute": "For each index i, scan the suffix after i (or the whole array except i) looking for an equal value. The first match returns true. This is straightforward and uses no extra memory, but every comparison is repeated work.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "Iterate left to right with an empty set. If the current number is already in the set, return true immediately. Otherwise add it. If the loop ends, every insertion succeeded, so all values were new: return false. Early exit on the first collision is useful when a duplicate sits near the front.",
        "why": "A set stores each distinct value at most once. The invariant at index i is that the set equals the set of values in nums[0..i-1]. Therefore nums[i] is a duplicate of some earlier element if and only if it is already a member. Hashing makes that test average O(1), so n tests cost linear time. The worst-case set size is n when there is no duplicate.",
        "walkthrough": "nums = [7, 2, 9, 2]. seen starts empty. 7 is new, seen = {7}. 2 is new, seen = {7, 2}. 9 is new, seen = {7, 2, 9}. The second 2 is already in the set, so return true without looking at any remaining elements (none here).",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Single-element array: no pair exists, so false.",
            "All elements equal: true on the second element.",
            "No duplicates at all, including a strictly increasing sequence.",
            "Negatives and zeros mixed with positives; equality is by value, not magnitude.",
        ],
        "mistakes": [
            "Adding first and then checking membership, which always finds the value you just inserted.",
            "Using a list for 'seen' so each membership test is O(n) and the method becomes quadratic.",
            "Comparing only adjacent elements without sorting, which misses duplicates that are not neighbors.",
        ],
        "takeaway": "Uniqueness is set membership: insert as you go, and a hit on an existing key is the duplicate.",
        "alternatives": "Sorting then scanning adjacent pairs is O(n log n) time and can be O(1) extra space if you may overwrite the input. That is slower than hashing on average but avoids a linear-size set. `len(nums) != len(set(nums))` is the same idea in one expression; the explicit loop can return earlier.",
    },
    3: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts = [0] * 26
        for char_s, char_t in zip(s, t):
            counts[ord(char_s) - ord("a")] += 1
            counts[ord(char_t) - ord("a")] -= 1
        return all(count == 0 for count in counts)
""",
        "plain": "Two strings are valid anagrams when they contain exactly the same characters with the same frequencies, just possibly in a different order. The inputs here are lowercase English letters.",
        "pattern": "Fixed-size frequency array of length 26. One string increments counts and the other decrements. If the two strings are anagrams, every bucket ends at zero. A length mismatch is an immediate reject because frequencies cannot match if the totals differ.",
        "brute": "Sort both strings and compare the sorted results. Equal sorted forms mean equal character bags. This is easy to explain but pays an n log n sort even though the alphabet has only 26 letters.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "If the lengths differ, return false. Allocate 26 integers. Walk both strings in lockstep: increment the bucket for s's character and decrement the bucket for t's character. After the walk, every bucket must be zero. Any leftover positive means s had extra copies of that letter; any negative means t did.",
        "why": "Anagrams are equality of character histograms. With a 26-letter alphabet the histogram is a 26-tuple. Adding s and subtracting t yields the zero vector exactly when the two histograms are identical. Length is a cheap filter: a histogram on n characters cannot equal one on m characters if n != m. Indexing by `ord(ch) - ord('a')` maps letters onto 0..25 without a hash table.",
        "walkthrough": "s = 'book', t = 'koob'. Lengths both 4. counts starts as 26 zeros. Pair (b, k): index 1 goes to 1, index 10 goes to -1. Pair (o, o): index 14 goes +1 then -1, net still 0. Pair (o, o): same, stays 0. Pair (k, b): index 10 goes from -1 to 0, index 1 goes from 1 to 0. All zeros, so true. For 'book' vs 'boot' the last pair would leave o at -1 and k at +1, so false.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Different lengths: false immediately, including empty vs nonempty.",
            "Both empty: true (two empty bags match).",
            "Same letters but different counts, e.g. 'aab' vs 'abb'.",
            "Already identical strings: still an anagram of each other.",
        ],
        "mistakes": [
            "Skipping the length check and then iterating only to min(len(s), len(t)), which can miss leftover characters.",
            "Using a set of characters, which ignores multiplicity ('aab' vs 'abb').",
            "Assuming Unicode and still using 26 buckets; this solution is for lowercase a-z only.",
            "Comparing Counter objects after only counting s, or mutating one Counter incorrectly.",
        ],
        "takeaway": "Anagrams are histogram equality. With a tiny alphabet, a 26-count array is O(n) time and O(1) space.",
        "alternatives": "Sorting both strings and comparing is the usual fallback: O(n log n) time, simple, and it works even if the alphabet is huge. `Counter(s) == Counter(t)` is the same histogram idea with a hash map; it is cleaner if the character set is not known to be 26 letters, at the cost of hash overhead and extra space proportional to distinct characters.",
    },
    4: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups: dict[tuple[int, ...], List[str]] = {}
        for word in strs:
            counts = [0] * 26
            for ch in word:
                counts[ord(ch) - ord("a")] += 1
            key = tuple(counts)
            if key not in groups:
                groups[key] = []
            groups[key].append(word)
        return list(groups.values())
""",
        "plain": "Partition a list of lowercase words so that each group contains every word that is an anagram of the others. Words that are not anagrams of each other go in different groups. Group order and order inside a group do not matter.",
        "pattern": "Hash map keyed by an anagram-invariant. Two words belong together exactly when they share the same character histogram. Encode that histogram as a 26-tuple (a hashable key), and append each word to the list stored under its key.",
        "brute": "For each word, compare it against every group already started by testing anagram-ness (sort both or count). If a group matches, append; otherwise start a new group. Each anagram test costs work in the word length, and you may compare against many groups, so this is roughly quadratic in the number of words.",
        "brute_complexity": ("O(n^2 * k)", "O(n * k)"),
        "optimal": "Create an empty map from 26-tuples to lists. For each word, build a length-26 count of its letters, freeze the counts as a tuple, and append the original word to that key's list. After one pass, the map values are the groups. Using the raw word as the key would split anagrams; using a sorted string also works but sorts every word.",
        "why": "Anagrams are the equivalence classes of the relation 'same letter multiset'. The 26-count tuple is a complete invariant of that multiset: equal tuples iff same letters with same frequencies, independent of order. Hashing the tuple therefore buckets exactly the equivalence classes. Each word is processed once, and counting it is linear in its length, so total time is linear in the total number of characters.",
        "walkthrough": "strs = ['dog', 'god', 'cat', 'tac', 'odg']. 'dog' counts d=1, g=1, o=1; start a group [dog]. 'god' produces the same 26-tuple, so the group becomes [dog, god]. 'cat' is c=1, a=1, t=1; a new group [cat]. 'tac' matches that second key: [cat, tac]. 'odg' matches the first key: [dog, god, odg]. The map yields two groups.",
        "complexity": ("O(n * k)", "O(n * k)"),
        "edges": [
            "A single word, or an empty input list: one group or no groups.",
            "Empty string among the words: all empty strings share the all-zero key and group together.",
            "Every word unique up to anagram: n singleton groups.",
            "All words are anagrams of each other: a single group of size n.",
        ],
        "mistakes": [
            "Using a sorted list as a dict key (unhashable); it must be a tuple or a joined string.",
            "Sorting characters in place on the original strings if the caller still needs the originals in the output groups.",
            "Counting with a mutable list as the key without converting to a tuple.",
            "Treating 'ab' and 'aabb' as the same because they use the same letters; the counts differ.",
        ],
        "takeaway": "Group by a canonical key. For lowercase anagrams, the 26-count tuple is that key and avoids sorting each word.",
        "alternatives": "A common key is `tuple(sorted(word))` (or `''.join(sorted(word))`). It is shorter to write and works for any comparable characters, but it costs O(k log k) per word instead of O(k). `Counter` is not hashable, so you would have to freeze it (`tuple(sorted(counter.items()))`) which is messier than a 26-tuple.",
    },
    5: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq: dict[int, int] = {}
        for value in nums:
            freq[value] = freq.get(value, 0) + 1

        buckets: List[List[int]] = [[] for _ in range(len(nums) + 1)]
        for value, count in freq.items():
            buckets[count].append(value)

        result: List[int] = []
        for count in range(len(buckets) - 1, 0, -1):
            for value in buckets[count]:
                result.append(value)
                if len(result) == k:
                    return result
        return result
""",
        "plain": "From an integer array, return k distinct values that appear most often. If several values share a frequency, any of them may be chosen as long as you return k values overall. The k answers may appear in any order.",
        "pattern": "Frequency map plus bucket sort on the counts. A value's frequency is an integer between 1 and n inclusive, so you can place each distinct value into bucket[frequency] and then read buckets from n down to 1 until you have collected k values. That replaces a heap's log n with array indexing.",
        "brute": "Count occurrences of every distinct value (a map or nested scans), put the (value, count) pairs in a list, and sort that list by count descending. Take the first k values. Sorting u distinct items is O(u log u), which is fine for small u but slower than linear when u is Theta(n).",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "First pass: count each value in a hash map. Frequencies cannot exceed n, so allocate n+1 empty lists (index = frequency). Put every distinct value into buckets[its count]. Then walk frequency from n down to 1, appending the values in each bucket onto the answer. Stop as soon as the answer has k elements. Empty buckets are skipped automatically.",
        "why": "After counting, the problem is 'select k items with the largest integer keys in 1..n'. Those keys live in a tiny range, so counting/bucket sort is linear in n plus the number of distinct values. You never sort the original array and you never pay log n per value. The invariant while scanning downward is that every value already appended is at least as frequent as anything still unread. Because the problem does not require a particular tie-break, dumping a whole bucket in list order is allowed until you hit k.",
        "walkthrough": "nums = [4, 4, 1, 4, 2, 2, 3], k = 2. Counts: 4 appears 3 times, 2 appears 2, 1 and 3 appear once. buckets[1] = [1, 3], buckets[2] = [2], buckets[3] = [4]. Start at frequency 3: take 4, result = [4]. Frequency 2: take 2, result = [4, 2] and size hits k, so return [4, 2]. The singleton bucket is never read.",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "k equals the number of distinct values: return all of them (the whole array's unique set).",
            "k = 1: only the mode; several modes may exist if frequencies tie at the top.",
            "Every value unique and k > 1: all frequencies are 1, so the first k distinct values from bucket 1 are a valid answer.",
            "One value occupies the entire array: that value is the only occupant of bucket n.",
        ],
        "mistakes": [
            "Allocating only max(freq) buckets incorrectly, or size n instead of n+1, so frequency n is out of range.",
            "Sorting the original array instead of grouping by frequency; equal values are not the same as frequent values when they are not contiguous after a bad sort key.",
            "Using a max-heap of all n elements rather than a min-heap of size k, or thinking the heap is required for O(n) time.",
            "Returning frequencies instead of the values, or returning more than k items by flushing a whole bucket past the quota.",
        ],
        "takeaway": "When the score you sort by is an integer in 1..n, bucket by that score and scan from the high end instead of using a heap.",
        "alternatives": "A min-heap of size k of (frequency, value) is the usual interview alternative: O(n log k) after counting. Quickselect on the unique values by frequency is average O(n) but worst-case quadratic unless you add safeguards. Full sort of the unique counts is O(n + u log u) and is what people write if they do not remember buckets.",
    },
    6: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result
""",
        "plain": "Build a new array where index i holds the product of every element except nums[i]. You must do it in linear time without using division, so a zero in the input cannot be handled by 'total product divided by nums[i]'.",
        "pattern": "Prefix and suffix products. The product of everyone except i is (product of nums[0..i-1]) times (product of nums[i+1..n-1]). Compute left products into the output on a forward pass, then multiply right products on a backward pass, keeping only a running scalar for the side you are scanning.",
        "brute": "For each index i, loop over all j != i and multiply. Zeros fall out naturally, but you do Theta(n) work per index. Division of the full product by nums[i] looks tempting and fails when nums[i] is 0, and it is banned by the problem even when it would work.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "Allocate the answer filled with ones. Forward: maintain prefix = product of everything strictly left of i. Write prefix into result[i], then multiply prefix by nums[i]. After this pass, result[i] is the left product (1 at index 0). Backward: maintain suffix = product of everything strictly right of i. Multiply result[i] by suffix, then multiply suffix by nums[i]. When both passes finish, result[i] is left * right.",
        "why": "Multiplication is associative, so splitting the excluded-self product into a left prefix and a right suffix is exact. The forward pass establishes result[i] = nums[0]*...*nums[i-1] with the invariant that prefix holds that same product just before the write. The backward pass multiplies in nums[i+1]*...*nums[n-1] while suffix holds that product. No element is ever multiplied into its own output slot. Extra memory besides the output is two scalars. Zeros: a single zero sits in one position; that index gets the product of the others (neither prefix nor suffix includes it), and every other index gets a 0 from the side that contains the zero. Two or more zeros make every output 0.",
        "walkthrough": "nums = [2, 3, 4, 5]. Forward: prefix=1, result = [1, _, _, _], prefix becomes 2; result = [1, 2, _, _], prefix 6; result = [1, 2, 6, _], prefix 24; result = [1, 2, 6, 24], prefix 120. Backward: suffix=1, result[3] *= 1 -> 24, suffix=5; result[2] *= 5 -> 30, suffix=20; result[1] *= 20 -> 40, suffix=60; result[0] *= 60 -> 60, suffix=120. Output [60, 40, 30, 24], which is 3*4*5, 2*4*5, 2*3*5, 2*3*4.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "A single zero: that index gets the product of the rest; all others get 0.",
            "Two or more zeros: every output entry is 0.",
            "Negatives: sign of each output is the product of the other signs; the algorithm does not special-case signs.",
            "Length 2: each output is simply the other element.",
        ],
        "mistakes": [
            "Dividing the total product by nums[i], which is forbidden and crashes or mis-handles zeros.",
            "Including nums[i] in the prefix or suffix (off-by-one on when you multiply the running product).",
            "Using two full extra arrays and then claiming O(1) extra space; the two-pass-into-output form is the O(1)-extra version (output does not count).",
            "Initializing result to zeros so the first pass writes 0 and the second pass cannot recover.",
        ],
        "takeaway": "The product excluding i splits into a prefix and a suffix. Two running products fill the output in O(n) without division.",
        "alternatives": "Two extra arrays L[i] and R[i] make the same math more obvious at the cost of O(n) extra space: answer[i] = L[i] * R[i]. Division of the full product works only when there are no zeros and is not allowed here.",
    },
    7: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows: List[set[str]] = [set() for _ in range(9)]
        cols: List[set[str]] = [set() for _ in range(9)]
        boxes: List[set[str]] = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                cell = board[r][c]
                if cell == ".":
                    continue
                box_index = (r // 3) * 3 + (c // 3)
                if cell in rows[r] or cell in cols[c] or cell in boxes[box_index]:
                    return False
                rows[r].add(cell)
                cols[c].add(cell)
                boxes[box_index].add(cell)
        return True
""",
        "plain": "Given a 9x9 board of digits and empty cells marked '.', decide whether the filled cells already obey Sudoku's uniqueness rules: a digit may not repeat in its row, its column, or its 3x3 box. The board does not have to be complete or uniquely solvable; only the filled digits are checked.",
        "pattern": "Three families of hash sets: one set per row, one per column, and one per 3x3 box. Each filled digit is a candidate membership test against those three sets. The box index is (r // 3) * 3 + (c // 3), which numbers the nine boxes left-to-right, top-to-bottom.",
        "brute": "For every filled cell, scan its entire row, column, and 3x3 box looking for another copy of the same digit. That repeats a lot of comparisons (each pair in a row is examined twice). It is still O(1) because the board is 9x9, but the set approach makes the three constraints uniform and easier to get right.",
        "brute_complexity": ("O(1)", "O(1)"),
        "optimal": "Create nine empty sets for rows, nine for columns, nine for boxes. Scan cells in row-major order. Skip '.'. For a digit d at (r, c), compute the box id, and if d is already in rows[r] or cols[c] or boxes[box], the board is invalid. Otherwise add d to all three. If the scan finishes, every filled digit was unique in its three units.",
        "why": "Sudoku validity is exactly 'no duplicate in any of 27 units' (9 rows + 9 cols + 9 boxes). A set per unit records the digits already claimed by that unit. Inserting as you scan means a collision is a second claim. Empty cells contribute nothing. Incomplete boards can still be valid because unused digits simply never appear in the sets. The box formula maps a 3x3 block to a single integer 0..8 so you do not need a nested 3x3 of sets.",
        "walkthrough": "Suppose row 4 is ['.', '.', '7', '.', '7', '.', '.', '.', '.'] and everything else is empty. First 7 at (4, 2): box = (4//3)*3 + (2//3) = 3. Sets are empty, so add '7' to rows[4], cols[2], boxes[3]. Next 7 at (4, 4): same row set already contains '7', so return false. If the second 7 were in a different row and box as well, you would still catch a column clash the same way.",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "Completely empty board: valid, because no digit repeats.",
            "A duplicate only inside a box, with unique rows and columns: still invalid.",
            "A full valid solved grid: all 27 sets end with nine digits each.",
            "Digits as strings '1'..'9'; comparing to the integer 7 would miss matches.",
        ],
        "mistakes": [
            "Wrong box index, e.g. (r % 3) * 3 + (c % 3), which identifies the cell inside a box rather than which box it is in.",
            "Treating '.' as a digit and failing when several empties share a unit.",
            "Checking only rows and columns and forgetting the boxes.",
            "Reusing one set for all rows (or clearing it incorrectly) so constraints leak across units.",
        ],
        "takeaway": "Validity is three independent uniqueness constraints. One set per row, column, and box turns each filled cell into three O(1) membership tests.",
        "alternatives": "You can encode seen digits in bitmasks of size 9 instead of sets. You can also run 27 separate 'are these 9 cells unique' passes. Nested scans without extra memory work because n=9 is constant, but they are easier to get off-by-one on the box bounds.",
    },
    8: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        longest = 0
        for num in values:
            if num - 1 in values:
                continue
            length = 1
            while num + length in values:
                length += 1
            longest = max(longest, length)
        return longest
""",
        "plain": "Among the integers present in the array, find the longest streak of consecutive values such as 3,4,5,6. Order in the array does not matter, and duplicates should not inflate the streak. Return the length of that streak (0 if the array is empty).",
        "pattern": "Hash set plus 'start of run' filtering. Put every number in a set for O(1) successor tests. Only begin a forward scan at values that have no predecessor (num - 1 is missing). That way each run is measured once, from its true left endpoint, and the total number of successor probes across all runs is O(n).",
        "brute": "Sort a copy, skip duplicates, and scan for the longest adjacent run where each step increases by 1. That is O(n log n) and easy. A worse brute, for each number, repeatedly searches the array for num+1, num+2, ... without a set, which can be cubic.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Build a set of all values. Initialize best = 0. For each distinct num, if num - 1 is also in the set, skip: this num is in the middle or end of some run. Otherwise num is a left endpoint. Count how far num, num+1, num+2, ... stay in the set, and update best. Duplicates disappeared when building the set.",
        "why": "A consecutive run is a maximal interval [L, R] of integers that are all present. L is the unique element of that interval whose predecessor is absent. If you start a while-loop at every element, you re-walk the same interval many times and lose the O(n) bound. Starting only at L means each present number is visited as a 'num + length' probe at most once. Set membership is average O(1), so the whole process is linear in the number of distinct values. Sorting is unnecessary because the set already answers 'is x+1 present?' without ordered iteration.",
        "walkthrough": "nums = [10, 4, 5, 3, 12, 11]. Set = {3,4,5,10,11,12}. 10 has no 9, so grow: 11 and 12 present, length 3. 4 has 3, skip. 5 has 4, skip. 3 has no 2, so grow: 4 and 5 present, length 3. 12 has 11, skip. 11 has 10, skip. Best is 3 (either 3-5 or 10-12).",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Empty array: length 0.",
            "All values identical: longest run is 1.",
            "Already a single run, including negatives and crossing zero, e.g. [-2, -1, 0, 1].",
            "Scattered singletons with no two consecutive: answer 1.",
        ],
        "mistakes": [
            "Starting a run from every number, which is still correct but can be O(n^2) on a long consecutive range.",
            "Iterating the original list instead of the set, so duplicate starts waste work (the skip still saves the inner loop, but you repeat the predecessor test).",
            "Using num + 1 in a set that you mutate while iterating.",
            "Sorting and then forgetting to ignore duplicates, which can break the 'adjacent difference == 1' check.",
        ],
        "takeaway": "O(n) consecutive-run length comes from hashing the values and only walking forward from numbers that have no predecessor.",
        "alternatives": "Sort, unique, and linear scan of adjacent differences is the clean O(n log n) version and is acceptable if the interviewer does not insist on linear time. Union-find on each (x, x+1) pair that both exist also works but is heavier than the start-of-run scan.",
    },
    9: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = 0
        count = 0
        for value in nums:
            if count == 0:
                candidate = value
            count += 1 if value == candidate else -1
        return candidate
""",
        "plain": "The array is guaranteed to contain a majority value: one integer that appears more than n/2 times. Return that value. You do not have to verify the guarantee with a second pass.",
        "pattern": "Boyer-Moore voting. Maintain a candidate and a balance count. Equal values increment the count; other values decrement it. When the count hits zero, the next value becomes the new candidate. The majority cannot be fully cancelled by the rest of the array, so it is still standing at the end.",
        "brute": "Count every value with a hash map and return the one whose count exceeds n/2. That is linear time but linear extra memory. Nested counting without a map is quadratic. Sorting and returning the middle element also works because the majority must occupy the median slot, at O(n log n) time.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "Set count = 0. For each value, if count is 0, adopt it as candidate. Then add +1 if it matches the candidate, else -1. After one pass, return candidate. No map, no sort. Because a majority is promised, you skip the verification scan that would be required if the input might have no majority.",
        "why": "Think of pairing: each time you see a non-candidate you 'spend' one previous candidate vote. If the candidate is not the majority, it will eventually be exhausted (count returns to 0) and a new candidate is chosen. The true majority appears more often than all other values combined, so it cannot be paired away completely. Any prefix that ends with count 0 has equal candidate vs rest in that prefix; the majority of the whole array still holds a majority in the remaining suffix, so the process is safe to restart. The final candidate is therefore the majority.",
        "walkthrough": "nums = [7, 7, 1, 7, 1, 7]. Start count=0. 7: adopt candidate=7, count=1. Next 7: match, count=2. 1: mismatch, count=1. 7: match, count=2. 1: mismatch, count=1. Last 7: match, count=2. Return 7. The two 1s cancelled two of the 7s but three 7s remain uncancelled.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "n = 1: the only element is the majority.",
            "Majority is the first element and also fills the tail after some noise.",
            "Majority appears only in the second half: count will reset and then lock onto it.",
            "Negative numbers and zeros; voting compares by equality, not magnitude.",
        ],
        "mistakes": [
            "Using Boyer-Moore when a majority is not guaranteed, then returning a candidate without a confirming count pass.",
            "Resetting the candidate without resetting the idea of count==0, or incrementing on every element.",
            "Returning the count instead of the candidate.",
            "Assuming the majority is unique among modes when frequencies can tie below or at n/2 — the problem statement is what makes uniqueness true here.",
        ],
        "takeaway": "A value that appears more than n/2 times survives a linear vote with O(1) memory: cancel mismatches, and whatever candidate is left is the majority.",
        "alternatives": "Hash-map frequencies are the obvious O(n) time / O(n) space approach. Sorting and picking nums[n//2] uses the fact that the majority occupies the median. Bitwise majority (count 1-bits per bit position) also works for integers but is more code.",
    },
    10: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)
        for index, value in enumerate(nums):
            missing ^= index ^ value
        return missing
""",
        "plain": "You have n distinct integers, each in the range 0 through n, so exactly one number from that closed range is absent. Return the missing one.",
        "pattern": "XOR cancellation. XOR is commutative, associative, and its own inverse: x ^ x = 0 and x ^ 0 = x. XOR every index in 0..n-1 together with n and together with every array value. Each number that is present appears twice (once as an index or as n, once as a value) and dies. The missing number appears only in the 0..n side and remains.",
        "brute": "For each candidate k from 0 to n, scan the array to see if k occurs. The absent k is the answer. Sorting and then looking for the first index i with nums[i] != i (after sort) is O(n log n). Gauss's formula n(n+1)/2 minus the sum of the array also works but needs care with overflow in other languages.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "Initialize missing = n (the index that is not produced by enumerate). Then for each index i and value v, do missing ^= i ^ v. Return missing. Equivalently XOR the range 0..n with all elements of nums. No extra set, no summation.",
        "why": "Let S be 0 ^ 1 ^ ... ^ n. Let A be the XOR of all array entries. S ^ A equals the unique value in {0,...,n} that is not in the array, because every present value hits both S and A. enumerate supplies 0..n-1, and the initial n supplies the last term of S, so one pass over the array builds S ^ A without a second loop. XOR never overflows and does not need 64-bit sums.",
        "walkthrough": "nums = [4, 1, 0, 2], n = 4, so the range is 0..4 and 3 is missing. Start missing=4. i=0,v=4: 4^0^4 = 0. i=1,v=1: 0^1^1 = 0. i=2,v=0: 0^2^0 = 2. i=3,v=2: 2^3^2 = 3. Return 3. Pairing view: 0,1,2,3,4 vs 4,1,0,2 leaves 3.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Missing 0: the array is a permutation of 1..n.",
            "Missing n: the array is a permutation of 0..n-1; the initial missing=n never gets cancelled.",
            "n = 1: either [0] missing 1, or [1] missing 0.",
            "The missing value sits in the middle of the range, not at an endpoint.",
        ],
        "mistakes": [
            "XORing only the array values, which yields garbage without the 0..n side.",
            "Using sum and then subtracting in a language where n(n+1)/2 overflows 32-bit ints; XOR avoids that class of bug.",
            "Starting the XOR at 0 and forgetting to include n when enumerate only goes to n-1.",
            "Building a set of nums and scanning 0..n, which is correct but O(n) extra memory the XOR solution does not need.",
        ],
        "takeaway": "A missing number in 0..n is the XOR of the full range with the given values: pairs cancel, the absence does not.",
        "alternatives": "Sum of 0..n minus sum(nums) is the same identity with addition. A boolean array or set of seen values is O(n) space. Cyclic-sort / swap-into-place also finds the hole but mutates the input.",
    },
    11: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        for value in nums:
            index = abs(value) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]
        disappeared: List[int] = []
        for index, value in enumerate(nums):
            if value > 0:
                disappeared.append(index + 1)
        return disappeared
""",
        "plain": "The array has length n and every entry is an integer between 1 and n. Some values are repeated, so some numbers in 1..n never appear. Return every missing number. The order of the answer does not matter.",
        "pattern": "In-place presence marking by sign. Index i is the slot for the number i+1. When you see a value v, flip nums[v-1] negative (using abs because that slot may already have been flipped). After one pass, any index whose value is still positive never had its number appear.",
        "brute": "Put every array value in a set, then collect each k in 1..n that is not in the set. Clear and correct, but it allocates a linear set. You could also sort and then walk 1..n against the sorted unique values.",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": "First loop: for each raw value, take abs(value)-1 as an index and, if that slot is still positive, negate it. Second loop: for each index i, if nums[i] is positive, i+1 was never marked, so it is missing. Use abs when reading values because earlier marks may have negated the number you need as an index. Only negate once so you do not flip back to positive on duplicates.",
        "why": "The array is already n slots long, and the domain is exactly 1..n, so the array can be a boolean presence map if you can store a bit without destroying the original values you still need to read. The sign bit is that extra channel: magnitude still encodes a later index, sign records 'this number was seen'. A duplicate tries to mark the same index twice; the positivity check keeps the sign stable. Numbers that never occur leave their slot positive. This is why the method is O(1) extra space aside from the answer list.",
        "walkthrough": "nums = [2, 2, 1, 4], n = 4, so 3 is missing. Value 2 -> index 1, negate nums[1]: [2, -2, 1, 4]. Second 2 -> index 1, already negative, leave it. Value 1 -> index 0, negate: [-2, -2, 1, 4]. Value 4 -> index 3, negate: [-2, -2, 1, -4]. Index 2 is still positive, so 3 disappeared. Return [3].",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "No missing numbers: the input is a permutation of 1..n, every slot ends negative, answer is empty.",
            "All entries equal to 1: missing 2..n, only index 0 is marked.",
            "Missing several numbers, not just one; the second pass collects all positive slots.",
            "n = 1: [1] -> []; there is no [0] case because values are in 1..n.",
        ],
        "mistakes": [
            "Forgetting abs when using a value as an index after earlier negations, which yields a negative index.",
            "Negating on every visit so a duplicate flips the sign back to positive and hides a seen number.",
            "Marking nums[value] instead of nums[value - 1], an off-by-one on 1-based values.",
            "Returning the negative markers or the indices instead of index+1.",
        ],
        "takeaway": "When values are in 1..n and you may mutate the array, the sign of nums[v-1] is a free presence bit.",
        "alternatives": "A hash set of the input, then a scan of 1..n for membership, is the non-mutating O(n) extra-space version. Boolean `seen = [False] * n` is the same idea with explicit extra memory. Cyclic sort (swap each v into index v-1) then collect indices that do not hold i+1 also works.",
    },
    12: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        xor = 0
        for value in nums:
            xor ^= value
        return xor
""",
        "plain": "Every integer in the array appears exactly twice, except for one integer that appears once. Return that singleton.",
        "pattern": "XOR fold. Pairing two equal numbers with XOR yields 0. Folding XOR across the whole array therefore cancels every pair and leaves the unpaired value. Initializing with 0 does not change the result because 0 is the identity for XOR.",
        "brute": "For each value, count how many times it occurs in the array and return the one with count 1. A hash set that removes on the second sighting is linear time but uses extra memory: add if missing, remove if present; the last remaining element is the answer.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "Set xor = 0. For each value, xor ^= value. Return xor. No branching, no extra structure. Order does not matter because XOR is commutative.",
        "why": "Write the multiset as {x} union pairs (a,a), (b,b), ... . Then a^a = 0 for each pair, and x ^ 0 ^ 0 ^ ... = x. Commutativity lets the two copies of a sit far apart in the array and still cancel. This identity fails if some value appears three times or if two different values appear once each; the problem's pairing guarantee is what makes a single XOR sufficient.",
        "walkthrough": "nums = [5, 8, 5, 2, 8]. xor = 0. 0^5 = 5. 5^8 = 13. 13^5 = 8 (the two 5s cancelled). 8^2 = 10. 10^8 = 2 (the two 8s cancelled). Return 2, the only value that never paired.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Single-element array: the XOR is that element.",
            "The singleton is at the front, middle, or tail; position is irrelevant.",
            "Negative numbers: XOR still pairs equal bit patterns, including the sign bit.",
            "Zero is the singleton: the paired values cancel to 0 and stay 0.",
        ],
        "mistakes": [
            "Using addition or subtraction of the whole array, which does not isolate the singleton without extra information.",
            "Hashing to a set and returning min(set) or set.pop() after a wrong update rule that left more than one element.",
            "Assuming the array is sorted so you can scan adjacent pairs, then forgetting the singleton can sit between pairs after a sort you never performed.",
        ],
        "takeaway": "When every extra copy comes in pairs, XOR is a constant-space counter that annihilates duplicates and keeps the unique value.",
        "alternatives": "A hash map of counts, or a set that deletes on the second visit, both use O(n) extra space. Sorting and scanning neighbors is O(n log n). For 'every value appears three times except one', XOR alone is not enough; you need bit counts mod 3 or a similar trick.",
    },
    13: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        seen = set(nums1)
        result: List[int] = []
        for value in nums2:
            if value in seen:
                result.append(value)
                seen.remove(value)
        return result
""",
        "plain": "Return the distinct integers that appear in both arrays. Multiplicity does not matter: if 4 appears twice in each array, 4 still appears once in the answer. Order does not matter.",
        "pattern": "Set membership. Build a set from the smaller array so lookups are O(1) and memory tracks the smaller input. Scan the other array; the first time a value hits the set, emit it and remove it so later duplicates of that value are not emitted again.",
        "brute": "For each distinct value in nums1 (or every value, skipping those already listed), scan nums2 for a match. Nested scans are O(n*m). Sorting both and two-pointer merging also works but is O(n log n + m log m) and still needs a skip for duplicates.",
        "brute_complexity": ("O(n * m)", "O(1)"),
        "optimal": "Swap so nums1 is the shorter. seen = set(nums1). Walk nums2; if value is in seen, append it and delete it from seen. Removal is what enforces uniqueness in the output without a second result set. Using the smaller array for the hash set keeps extra memory down when sizes differ a lot.",
        "why": "Set intersection is exactly 'x is in A and x is in B'. Hashing A makes the test for each element of B average O(1). Deleting from the set after a hit means each x is output at most once even if B repeats it. You do not need to unique A separately because a set already collapsed A's duplicates. Swapping to hash the smaller side does not change the intersection, only the memory footprint.",
        "walkthrough": "nums1 = [4, 9, 4, 5], nums2 = [9, 4, 8]. nums2 is shorter, so after the swap we hash {9, 4, 8} and scan [4, 9, 4, 5]. 4 is in the set: emit 4 and remove 4. 9 is in the set: emit 9 and remove 9. The second 4 is not in the set anymore, and 5 never was. Result [4, 9]. Duplicates on either side cannot appear twice in the output.",
        "complexity": ("O(n + m)", "O(min(n, m))"),
        "edges": [
            "One array empty: intersection is empty.",
            "Arrays equal as sets: the answer is that set in some order.",
            "No shared values: empty result.",
            "All duplicates on one side, a single copy on the other: still one output copy.",
        ],
        "mistakes": [
            "Returning values with multiplicity (that is the follow-up problem, Intersection II).",
            "Converting both to sets and then iterating a list that still contains duplicates without a result set, producing repeats.",
            "Hashing the larger array when the smaller one would fit in less memory.",
            "Using XOR or subtraction identities, which do not compute set intersection.",
        ],
        "takeaway": "Set intersection is a hash set of one input plus a scan of the other, deleting on hit if you need unique output.",
        "alternatives": "`list(set(nums1) & set(nums2))` is the same algorithm with both sides hashed. Sorting both arrays and two-pointer advancing the smaller head also produces the intersection in O(n log n + m log m) without a hash table, which can matter if the interviewer forbids extra memory beyond a few pointers (aside from the output).",
    },
    14: {
        "imports": "from collections import Counter\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        counts = Counter(nums1)
        result: List[int] = []
        for value in nums2:
            remaining = counts[value]
            if remaining > 0:
                result.append(value)
                counts[value] = remaining - 1
        return result
""",
        "plain": "Return a multiset intersection of two integer arrays: each shared value appears min(count_in_A, count_in_B) times in the result. Order does not matter. This is not the unique-value intersection; repeats count.",
        "pattern": "Frequency map of the smaller array, then a consuming scan of the larger. The map stores how many copies you are still allowed to emit. Each time the second array presents a value with leftover count, you emit one copy and decrement. When a count hits zero, further copies in the second array are ignored.",
        "brute": "For each element of nums1, search nums2 for an unused matching slot (mark visited). That is O(n*m) and needs a parallel boolean array. Sorting both and two-pointer advancing, emitting on equal values and always consuming one copy, is a valid O(n log n + m log m) alternative.",
        "brute_complexity": ("O(n * m)", "O(n + m)"),
        "optimal": "If nums1 is longer, swap so you count the smaller. counts = Counter(nums1). Walk nums2; if counts[value] is positive, append value and subtract one. Do not delete keys unless you want to; a zero remaining is enough. Counter returns 0 for missing keys, so values only in nums2 never emit.",
        "why": "Multiset intersection at x is min(a_x, b_x). Storing a_x and then walking B decrements a_x once per B occurrence until a_x is exhausted. You therefore emit exactly min(a_x, b_x) copies: you cannot emit more than a_x because the counter stops, and you cannot emit more than b_x because you only decrement when B actually shows x. Hashing the smaller array bounds extra memory by min(n, m) distinct keys in the worst case, and the scan is linear in the other length.",
        "walkthrough": "nums1 = [7, 7, 3, 7], nums2 = [7, 3, 7]. Smaller is nums2, counts = {7: 2, 3: 1}. Walk nums1: 7 remaining 2 -> emit 7, left 1. Next 7 remaining 1 -> emit 7, left 0. 3 remaining 1 -> emit 3, left 0. Last 7 remaining 0 -> skip. Result [7, 7, 3], which matches min counts (7 appears 3 vs 2, 3 appears 1 vs 1).",
        "complexity": ("O(n + m)", "O(min(n, m))"),
        "edges": [
            "No overlap: every remaining check is 0, empty result.",
            "One array is all copies of a value the other has once: result has one copy.",
            "Identical arrays: the result is a copy of either array (same multiset).",
            "Empty partner: Counter of empty or a walk over empty yields [].",
        ],
        "mistakes": [
            "Using a set, which collapses counts and under-emits duplicates.",
            "Counting both arrays fully and then forgetting to take min, or iterating keys of the union instead of emitting min copies.",
            "Decrementing even when remaining is already 0, driving counts negative and skipping later logic, or using `counts[value] -= 1` without a guard (harmless for emission if you check > 0 first; unguarded decrement can go negative and still be OK if you test > 0, but a missing guard emits extras).",
            "Swapping to count the larger array without reason, wasting space.",
        ],
        "takeaway": "Unique intersection uses a set; multiset intersection uses counts and consumes one ticket per emitted copy.",
        "alternatives": "Sort both arrays and two-pointer: when heads are equal, emit and advance both; otherwise advance the smaller head. That version is good if inputs arrive already sorted (the follow-up on LeetCode). A full Counter on both and a loop over keys emitting `min` copies is clearer but hashes both sides.",
    },
    15: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isHappy(self, n: int) -> bool:
        seen: set[int] = set()
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            while n > 0:
                digit = n % 10
                total += digit * digit
                n //= 10
            n = total
        return n == 1
""",
        "plain": "Replace a positive integer by the sum of the squares of its decimal digits, and repeat. If you ever reach 1, the number is happy. If the process loops without hitting 1, it is not.",
        "pattern": "Hash set of previously seen sums. Each step is a deterministic function f(n) = sum of squared digits. The sequence either reaches 1 or enters a cycle of unhappy numbers. Recording every value you have already processed detects that cycle the moment a sum repeats.",
        "brute": "Iterate f without storing history, and stop after an arbitrary large number of steps. That can loop forever on unhappy inputs if the cap is missing, or it can mis-classify a slow happy number if the cap is too small. Storing seen values is the reliable brute-turned-optimal.",
        "brute_complexity": ("O(log n)", "O(1)"),
        "optimal": "seen starts empty. While n is not 1 and n is not in seen, add n to seen, then replace n by the sum of squares of its digits (n % 10 and n //= 10). After the loop, return whether n == 1. If you left because n was already in seen, you found a cycle and the number is unhappy.",
        "why": "f maps positive integers to a strictly smaller range once n has more than a couple of digits: a d-digit number maps to at most 81d, which has fewer digits for large n. So after a short prefix the state space is tiny (in practice, values quickly fall below a few hundred). A finite directed graph on those states means every path hits a cycle. There is a unique cycle that contains 1, namely the fixed point 1 itself, and another well-known cycle starting at 4. The seen set is Floyd's idea without two pointers: repeat visit => cycle, and if that repeated value is not 1 you are on the unhappy cycle. Digit extraction is O(number of digits) per step.",
        "walkthrough": "n = 82. seen empty. 82 is new; 8^2 + 2^2 = 64+4 = 68. 68 is new; 36+64 = 100. 100 is new; 1+0+0 = 1. Loop ends with n == 1, happy. For n = 2: 2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4. When 4 appears the second time it is already in seen, n != 1, so false.",
        "complexity": ("O(log n)", "O(log n)"),
        "edges": [
            "n = 1: already happy, the while condition fails immediately.",
            "n = 7: a one-digit happy number that climbs then drops to 1 (7 -> 49 -> 97 -> 130 -> 10 -> 1).",
            "n = 4: enters the unhappy cycle immediately.",
            "Large n: the first application of f collapses it toward a small range; the set stays small.",
        ],
        "mistakes": [
            "Forgetting to record n before computing the next sum, or recording the next sum only, so you miss a cycle that repeats the current n.",
            "Using n % 10 without integer division, so the inner loop never terminates.",
            "Comparing against a list with linear scans instead of a set, which is still fine for this tiny state space but is the wrong habit.",
            "Stopping at 0: 0 is not 1, and 0 maps to 0, a cycle that is not happy.",
        ],
        "takeaway": "Happy numbers are a cycle-detection problem on the sum-of-squared-digits map; a seen set (or Floyd) tells 1 from the unhappy loop.",
        "alternatives": "Floyd's tortoise and hare (two pointers advancing f once and twice) detects the cycle in O(1) extra memory. Hard-coding 'unhappy if you hit 4' also works because every unhappy chain reaches that cycle, but the seen-set argument is what you should be able to justify.",
    },
}
