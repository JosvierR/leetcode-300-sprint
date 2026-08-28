"""Content for sprints 016-030."""

PROBLEMS = {
    16: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_to_t: dict[str, str] = {}
        t_to_s: dict[str, str] = {}
        for source, target in zip(s, t):
            mapped = s_to_t.get(source)
            if mapped is not None and mapped != target:
                return False
            reverse = t_to_s.get(target)
            if reverse is not None and reverse != source:
                return False
            s_to_t[source] = target
            t_to_s[target] = source
        return True
""",
        "plain": """Two strings are isomorphic when you can rename the letters of the first into the second without collisions. Each source character must always produce the same target character, and two different source characters cannot share a target. The mapping is a bijection on the characters that actually appear.""",
        "pattern": """This is a one-to-one correspondence check. One map is not enough: s->t catches a character that tries to mean two different things, but you still need t->s so two source characters cannot collapse onto the same target. Zip the strings and reject the first conflict.""",
        "brute": """Try every possible substitution from the alphabet of s onto the alphabet of t and test whether applying it reproduces t. That search is exponential in the number of distinct characters. A slightly cheaper brute force encodes each string by the first index where each character appears and compares the encodings, which is already close to the linear solution.""",
        "brute_complexity": ("O(k!)", "O(k)"),
        "optimal": """Walk both strings in lockstep. For characters source and target at the same index, look up source in s_to_t. If it is already bound to a different target, fail. Look up target in t_to_s. If it is already bound to a different source, fail. Otherwise record both directions. If the scan finishes, the mapping is a consistent bijection.""",
        "why": """A function from s-characters to t-characters is an isomorphism of strings exactly when it is well-defined (same source, same target) and injective (different sources, different targets). Injectivity of a finite map is equivalent to the reverse map also being a function, so the second dictionary is the injectivity check. Positions never need random access: a conflict, if it exists, appears at the first index that violates one of those two rules.""",
        "walkthrough": """s = 'abca', t = 'zxyz'. Index 0 binds a->z and z->a. Index 1 binds b->x and x->b. Index 2 binds c->y and y->c. Index 3 sees a again; s_to_t[a] is z, which matches the current target, and t_to_s[z] is a, so the pair is consistent. Result True. Contrast s = 'abca', t = 'zxzy': at index 2, c wants z, but z is already reverse-mapped to a, so t_to_s rejects it. Two sources cannot share z.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Equal strings, including the empty pair",
            "Every character distinct in both strings",
            "One character mapped onto itself mixed with real substitutions",
            "Same length but a many-to-one collapse such as 'ab' vs 'aa'",
            "A later repeat that disagrees with an earlier binding",
        ],
        "mistakes": [
            "Keeping only s->t, which accepts 'ab' -> 'aa'",
            "Comparing sets of characters instead of positional pairing",
            "Forgetting that a character may legally map to itself",
            "Using one shared map keyed by both alphabets, which collides when s and t share letters with different roles",
        ],
        "takeaway": """Isomorphism of strings is a bijection check: two maps, one for each direction, updated on the same pass.""",
        "alternatives": """Encode each string by the first index of every character (`paper` and `title` both become `0,1,2,3,1`) and compare the two encodings. Same linear scan, slightly more opaque in an interview.""",
    },
    17: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        char_to_word: dict[str, str] = {}
        word_to_char: dict[str, str] = {}
        for ch, word in zip(pattern, words):
            mapped = char_to_word.get(ch)
            if mapped is not None and mapped != word:
                return False
            reverse = word_to_char.get(word)
            if reverse is not None and reverse != ch:
                return False
            char_to_word[ch] = word
            word_to_char[word] = ch
        return True
""",
        "plain": """A pattern string is a template of letters, and a sentence is a template of words. They match when there is a bijection: each pattern letter always stands for the same word, and each word is claimed by only one letter. Lengths after splitting the sentence must agree with the pattern length or the answer is immediately false.""",
        "pattern": """Same bijection idea as isomorphic strings, except the right-hand side is tokens rather than characters. Split once, then maintain pattern->word and word->pattern. A length mismatch is a cheap reject before any hashing.""",
        "brute": """If the pattern has k distinct letters, try every injection into the set of distinct words and test the generated sentence. Factorial in the number of distinct tokens. Sorting both sides and comparing uniqueness counts also fails, because it ignores order.""",
        "brute_complexity": ("O(k!)", "O(k)"),
        "optimal": """Split s on whitespace into words. If the token count differs from len(pattern), return False. Then zip letters with words. On a conflict in either dictionary, return False. Recording both directions in the same loop is enough; there is no second pass.""",
        "why": """The pattern is a coloring of positions. Two positions must have the same word exactly when they have the same pattern letter. That is the definition of a bijection between the letter set and the word set, pulled back to the sequence. split() produces the word sequence; the two maps enforce the two directions of that bijection.""",
        "walkthrough": """pattern = 'xyx', s = 'red blue red'. After split, three tokens match three letters. x->red and red->x, then y->blue and blue->y, then x again with red, which matches both maps. True. Now s = 'red blue blue': the third letter is x, which is bound to red, but the third word is blue, so char_to_word fails. The case 'xyx' vs 'red red red' fails the other way: y tries to claim red, but red already belongs to x.""",
        "complexity": ("O(n)", "O(k)"),
        "edges": [
            "Pattern and token counts disagree, including extra spaces producing a different split",
            "Single-letter pattern with a single word",
            "All pattern letters identical, so every word must be the same",
            "All words identical, so the pattern must be a single repeated letter",
            "A word that looks like a pattern letter, such as the word 'a' under pattern 'a'",
        ],
        "mistakes": [
            "Using str.split(' ') vs split() inconsistently when thinking about multiple spaces",
            "One dictionary only, which lets two letters share a word",
            "Zipping without a length check, which silently truncates",
            "Comparing Counter(pattern) to Counter(words) and ignoring positions",
        ],
        "takeaway": """Word pattern is isomorphic strings with tokens: split, then bijection both ways.""",
        "alternatives": """After the length check, `len(set(zip(pattern, words))) == len(set(pattern)) == len(set(words))` is a compact bijection test. The two-map loop is easier to explain and debug.""",
    },
    18: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        counts = [0] * 26
        for ch in magazine:
            counts[ord(ch) - ord("a")] += 1
        for ch in ransomNote:
            idx = ord(ch) - ord("a")
            counts[idx] -= 1
            if counts[idx] < 0:
                return False
        return True
""",
        "plain": """You may cut letters out of a magazine to assemble a ransom note. Each magazine character can be used at most once, and leftover magazine letters are fine. The note is possible exactly when every letter in it appears in the magazine at least as many times.""",
        "pattern": """Frequency counting with a tiny alphabet. Twenty-six buckets replace a hash map. Count the supply, then spend it; the first negative bucket means the note asked for a letter that was not there.""",
        "brute": """For each character in the note, scan the magazine for an unused copy and mark it consumed. That is quadratic and also mutates a copy of the magazine. Sorting both strings and scanning with two pointers works but pays an extra n log n.""",
        "brute_complexity": ("O(n * m)", "O(m)"),
        "optimal": """Allocate an array of 26 integers. Increment a bucket for every magazine character. Then walk the note, decrementing the matching bucket. If a bucket would go negative, the magazine cannot cover that letter. If the note is exhausted, every demand was paid.""",
        "why": """Construction is a multiset inclusion test: the note's character bag must be a sub-bag of the magazine's. Subtracting counts in place computes bag difference; a negative entry is the witness that inclusion failed. Alphabet size is constant, so the array is O(1) space and avoids hashing.""",
        "walkthrough": """ransomNote = 'aabbc', magazine = 'abacabd'. After the magazine pass the buckets are a:3, b:2, c:1, d:1. Spend a -> 2, a -> 1, b -> 1, b -> 0, c -> 0. None went negative, so True. If the note were 'aabbcdz', the z decrement hits a zero bucket and returns False immediately.""",
        "complexity": ("O(n + m)", "O(1)"),
        "edges": [
            "Empty note, which is always constructible",
            "Empty magazine with a nonempty note",
            "Note identical to the magazine",
            "Note that uses a letter more times than the magazine provides",
            "Magazine has extra letters the note never uses",
        ],
        "mistakes": [
            "Using a set, which collapses duplicate letters and wrongly accepts 'aa' from 'a'",
            "Counting the note first and comparing to magazine without allowing surplus magazine letters",
            "Assuming letters are unique or case-sensitive beyond lowercase a-z",
            "Building a full hash map when a 26-slot array is enough and clearer",
        ],
        "takeaway": """Ransom note is multiset inclusion: count supply, spend demand, reject on a negative bucket.""",
        "alternatives": """`Counter(magazine)` minus the note, or `not Counter(ransomNote) - Counter(magazine)`. The array version makes the O(1) alphabet explicit.""",
    },
    19: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }
        total = 0
        for i, ch in enumerate(s):
            current = values[ch]
            if i + 1 < len(s) and current < values[s[i + 1]]:
                total -= current
            else:
                total += current
        return total
""",
        "plain": """Roman numerals are a sum of letter values, except a smaller symbol immediately before a larger one is subtracted instead of added. IV is 4, IX is 9, XL is 40, and the same idea applies at 400 and 900. Given a well-formed numeral, evaluate that signed sum.""",
        "pattern": """Local lookahead on a value table. You do not need to parse subtractive pairs as special tokens. At each index, compare the current value to the next one: smaller means this character is the left half of a subtractive pair, so subtract; otherwise add.""",
        "brute": """Replace the six subtractive substrings (CM, CD, XC, XL, IX, IV) with their values first, then add whatever single letters remain. That works but is easy to get order-wrong if you replace greedily in the wrong sequence. Recursively splitting on pair boundaries is heavier than a single pass.""",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": """Map each Roman letter to its integer. Scan left to right. If the current value is strictly less than the next letter's value, subtract the current value; else add it. The last character has no next letter, so it is always added. The running total is the Arabic value.""",
        "why": """In a valid numeral, a subtractive pair is exactly a rise in value from one character to the next. Subtracting the left character and later adding the right one yields (right - left), which is the pair's contribution. Non-decreasing steps are ordinary additive terms. Because subtractive pairs never nest or overlap, a one-token lookahead is a complete parser.""",
        "walkthrough": """s = 'CMXLIX'. C=100 is less than M=1000, so total = -100. M is not less than X, add 1000 -> 900. X=10 is less than L=50, subtract -> 890. L added -> 940. I=1 is less than X=10, subtract -> 939. X added -> 949. Check: CM=900, XL=40, IX=9, sum 949.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Single character such as 'M' or 'I'",
            "Purely additive string such as 'XXVII'",
            "Stacked subtractive pairs such as 'CMXLIX'",
            "The smallest subtractive pair 'IV' and the largest 'CM'",
            "A long run of the same letter such as 'MMM'",
        ],
        "mistakes": [
            "Adding every letter and only handling pairs in a separate regex, which double-counts if you are not careful",
            "Comparing to the previous character instead of the next, which signs the pair backwards",
            "Forgetting the last index has no neighbor and must be added",
            "Hard-coding only IV and IX and missing XL, XC, CD, CM",
        ],
        "takeaway": """Roman to integer is a signed scan: subtract when the current value is smaller than the next, otherwise add.""",
        "alternatives": """Walk right to left, always add, and subtract when the current value is less than the running 'max seen to the right'. Same O(n), one extra variable.""",
    },
    20: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def intToRoman(self, num: int) -> str:
        pairs = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]
        parts: list[str] = []
        for value, symbol in pairs:
            count, num = divmod(num, value)
            if count:
                parts.append(symbol * count)
        return "".join(parts)
""",
        "plain": """Convert a positive integer into its canonical Roman representation. The numeral should use the standard subtractive shortcuts (4, 9, 40, 90, 400, 900) rather than four identical letters in a row, and it should use as few symbols as the usual greedy form allows.""",
        "pattern": """Greedy by denomination, just like making change when the coin system is canonical. List value/symbol pairs from largest to smallest, including the six subtractive compound symbols, and peel as many of each as the remainder allows.""",
        "brute": """Build the string from repeated 1s and then replace runs with V, X, and so on, finally substituting IIII with IV. That is a pile of special cases. Searching all concatenations of symbols that sum to num is exponential and needs a uniqueness rule to pick the canonical form.""",
        "brute_complexity": ("O(num)", "O(num)"),
        "optimal": """Store the thirteen (value, symbol) pairs: 1000/M, 900/CM, 500/D, 400/CD, 100/C, 90/XC, 50/L, 40/XL, 10/X, 9/IX, 5/V, 4/IV, 1/I. For each pair, take count = num // value, append symbol count times, and set num %= value. Concatenate. Because the list already contains the subtractive forms, you never emit four identical digits.""",
        "why": """The Roman system with subtractive pairs is a canonical coin system for 1..3999: the greedy choice of the largest available symbol never blocks a better combination. Including 900, 400, 90, 40, 9, and 4 as first-class denominations is what makes greedy correct; without them greedy would emit IIII instead of IV. Each step strictly decreases num, so the loop terminates with a unique remainder-zero representation.""",
        "walkthrough": """num = 247. 247 // 100 = 2 -> 'CC', remainder 47. 47 // 40 = 1 -> 'XL', remainder 7. 7 // 5 = 1 -> 'V', remainder 2. 2 // 1 = 2 -> 'II'. Result 'CCXLVII'. Another pass: 94 takes XC once (remainder 4) then IV once, giving 'XCIV'.""",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "1 maps to I and 3999 maps to MMMCMXCIX",
            "Values that hit a subtractive pair exactly: 4, 9, 40, 90, 400, 900",
            "A value just below a subtractive pair, such as 3 or 8",
            "Multiples of 1000 only",
            "A mixed number that uses several subtractive pairs, such as 944",
        ],
        "mistakes": [
            "Omitting the six subtractive denominations and then trying to patch IIII after the fact",
            "Sorting pairs ascending, which emits tiny symbols first",
            "Using a loop of 1s instead of divmod, which is slower to explain and easier to off-by-one",
            "Building with string concatenation in a huge loop when a parts list is enough (constraints are tiny either way)",
        ],
        "takeaway": """Integer to Roman is greedy change-making once 4, 9, 40, 90, 400, and 900 sit in the denomination list.""",
        "alternatives": """Four parallel arrays for thousands, hundreds, tens, and ones, indexed by each decimal digit. Same result, more tables to memorize.""",
    },
    21: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        for i, ch in enumerate(strs[0]):
            for word in strs[1:]:
                if i >= len(word) or word[i] != ch:
                    return strs[0][:i]
        return strs[0]
""",
        "plain": """Given a list of strings, find the longest prefix that every string begins with. If they share nothing at the start, the answer is the empty string. The prefix cannot be longer than the shortest input.""",
        "pattern": """Vertical scan: compare column i across all strings before moving to column i+1. The first mismatch or a string that runs out of characters is the cut. Equivalently, start from the first word and shrink that candidate whenever a later word disagrees.""",
        "brute": """The brute check tests every possible prefix of the first string against every other string. There are up to L candidate lengths and n strings, so you rescan prefixes over and over. A trie of all strings also works but is extra structure for a linear scan.""",
        "brute_complexity": ("O(n * L^2)", "O(1)"),
        "optimal": """Treat strs[0] as the reference. For each character index i, look at that index in every other word. If some word is shorter than i+1 or disagrees, return the reference sliced to i. If the reference is exhausted with no mismatch, the whole first string is a common prefix.""",
        "why": """A common prefix is a property of columns: position i is in the answer iff every string has an ith character and those characters are equal. The first failing column is therefore the exact length of the LCP. Scanning vertically finds that column without revisiting earlier agreements. Returning the reference slice reuses memory of the first string instead of building a new buffer character by character.""",
        "walkthrough": """strs = ['interview', 'integer', 'internal']. Column 0-3 are i,n,t,e in every word. Column 4 is r vs g vs r. The g in 'integer' breaks the column, so return 'interview'[:4] = 'inte'. If the list were ['car', 'cart', 'carbon'], columns c,a,r all match and 'car' ends, so the answer is 'car'.""",
        "complexity": ("O(S)", "O(1)"),
        "edges": [
            "A single string, whose LCP is itself",
            "One empty string in the list, which forces an empty prefix",
            "No shared first character",
            "All strings identical",
            "The shortest string is a prefix of every other string",
        ],
        "mistakes": [
            "Comparing full strings for equality instead of prefixes",
            "Assuming the first string is the shortest",
            "Horizontal shrinking that forgets to cut when a later word is shorter",
            "Returning the first string when the list is empty (guard it)",
        ],
        "takeaway": """Longest common prefix is the first vertical mismatch: scan columns, slice at the failure.""",
        "alternatives": """Horizontal scanning: set prefix = strs[0], then for each later word while not word.startswith(prefix): prefix = prefix[:-1]. Same asymptotic cost if you are careful, but the inner shrink can re-compare the same head many times. Divide-and-conquer LCP of halves is neat on paper and slower in practice.""",
    },
    22: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i, value in enumerate(nums):
            if value <= 0 or value > n:
                nums[i] = n + 1
        for value in nums:
            index = abs(value) - 1
            if 0 <= index < n:
                nums[index] = -abs(nums[index])
        for i, value in enumerate(nums):
            if value > 0:
                return i + 1
        return n + 1
""",
        "plain": """You are given an unsorted array of integers that may include negatives, zeros, and numbers larger than the length. Return the smallest positive integer that does not appear. The hitch is to do it in linear time and constant extra memory, so you cannot allocate a boolean set of seen positives.""",
        "pattern": """The answer is in 1..n+1. That bounded range is the permission to use the array itself as a hash table of presence. Ignore anything outside 1..n, then mark index value-1 to record that value was seen. The first unmarked index is the missing positive.""",
        "brute": """Sort, then scan for the first gap in the positive run, skipping non-positives. That is n log n. A hash set of all positives is linear time but linear extra space, which the constraints forbid.""",
        "brute_complexity": ("O(n log n)", "O(1)"),
        "optimal": """Let n = len(nums). First rewrite every non-positive and every value > n to the sentinel n+1; those cannot be the answer's witnesses inside the array. Then, for each remaining value v, if 1 <= abs(v) <= n, mark index abs(v)-1 by making that cell negative (use -abs so a duplicate mark stays negative). Finally scan left to right: the first positive cell means that index+1 was never seen. If every cell is marked, the missing value is n+1.""",
        "why": """For an array of length n, if every integer in 1..n appears, the missing positive is n+1. Otherwise it is the smallest hole in 1..n. So only n bits of presence matter. Sign-flipping cell i encodes 'i+1 was present' without a second array. Values <= 0 or > n are noise: they are not keys in that table, and leaving them in place would either skip a valid slot or write out of range, which is why they are replaced first. abs() lets a cell serve as both a key (its magnitude) and a mark (its sign).""",
        "walkthrough": """nums = [2, -3, 2, 1, 5], n = 5. Rewrite non-positives and >5: -3 becomes 6, giving [2, 6, 2, 1, 5]. Mark 2 -> index 1 becomes -6. 6 is out of range. 2 again, index 1 stays negative. 1 -> index 0 becomes -2. 5 -> index 4 becomes -5. Array is now [-2, -6, 2, 1, -5]. Index 2 is still positive, so 3 was never seen. Return 3.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Array of all non-positives, answer 1",
            "Already a permutation of 1..n, answer n+1",
            "1 missing but 2..n present",
            "Duplicates of a valid number mixed with large values",
            "A single element 1 (answer 2) or a single element 7 (answer 1)",
        ],
        "mistakes": [
            "Hashing seen values and claiming O(1) space",
            "Marking without converting non-positives first, so a negative key looks already marked",
            "Writing nums[value] instead of nums[value-1], off by one",
            "Using -nums[index] instead of -abs(...), which flips a duplicate back to positive",
            "Forgetting the n+1 fallback when 1..n are all present",
        ],
        "takeaway": """First missing positive lives in 1..n+1: treat the array as a sign-bit presence map and ignore everything outside that range.""",
        "alternatives": """Cyclic sort: while nums[i] is in 1..n and not already at index nums[i]-1, swap it there. Then the first index whose value is not i+1 is the answer. Same bounds, more swapping, same O(1) extra space.""",
    },
    23: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])
        first_row_zero = any(matrix[0][j] == 0 for j in range(cols))
        first_col_zero = any(matrix[i][0] == 0 for i in range(rows))
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        if first_row_zero:
            for j in range(cols):
                matrix[0][j] = 0
        if first_col_zero:
            for i in range(rows):
                matrix[i][0] = 0
""",
        "plain": """If a cell is zero, its entire row and entire column must become zero. Other nonzero values survive unless they sit on a doomed row or column. The in-place version cannot spend an extra O(m+n) boolean array; it has to remember which rows and columns to clear using the matrix itself.""",
        "pattern": """Sentinel row and sentinel column. The first row records which columns contain a zero, the first column records which rows contain a zero, and two booleans remember whether those sentinel lines originally contained a zero so you can clear them last.""",
        "brute": """Copy the matrix, scan the copy for zeros, and write whole rows and columns into the original. Extra O(mn) space. Recording row and column flags in two extra arrays is the usual O(m+n) solution and is the right first answer before the interviewer asks for O(1) space.""",
        "brute_complexity": ("O(mn)", "O(mn)"),
        "optimal": """Scan the first row and first column to set first_row_zero and first_col_zero. Then scan the interior: on a zero at (i, j), write 0 into matrix[i][0] and matrix[0][j]. Those two lines are now markers. Second interior pass: if a cell's row marker or column marker is 0, set the cell to 0. Finally, if first_row_zero, clear row 0; if first_col_zero, clear column 0. Clearing sentinels last avoids erasing markers before they are used.""",
        "why": """A zero at (i, j) with i, j >= 1 must zero row i and column j, which you can record in a single bit each. matrix[i][0] and matrix[0][j] are exactly those bits, because the interior pass never needs the old nonzero values stored there once you have decided the row or column is doomed. The original zeros in row 0 or column 0 cannot be stored in themselves without losing the distinction 'this sentinel was a marker I wrote' vs 'this sentinel was originally zero', so they get their own booleans and a delayed wipe.""",
        "walkthrough": """Matrix [[1, 2, 3], [4, 0, 6], [7, 8, 9]]. First row and first column have no original zeros. Interior zero at (1, 1) marks matrix[1][0] and matrix[0][1], producing [[1, 0, 3], [0, 0, 6], [7, 8, 9]]. Interior rewrite: (1, 2) dies from the row marker, (2, 1) dies from the column marker, giving [[1, 0, 3], [0, 0, 0], [7, 0, 9]]. Sentinels stay, because the original first row and column were nonzero. The lingering 0 at (0, 1) is correct: column 1 had a zero.""",
        "complexity": ("O(mn)", "O(1)"),
        "edges": [
            "Zero only in the first row, which must not be confused with a column marker you wrote",
            "Zero only in the first column",
            "Zero at (0, 0), which belongs to both sentinels",
            "A 1x1 matrix that is 0 or nonzero",
            "Already all zeros, or a matrix with no zeros at all",
        ],
        "mistakes": [
            "Zeroing a row as soon as you see a zero, which creates new zeros that then zero extra columns",
            "Clearing the first row before using it as a marker table",
            "Forgetting the two booleans and treating matrix[0][0] as both row and column flag",
            "Allocating row[] and col[] after claiming O(1) space",
        ],
        "takeaway": """Set-matrix-zeroes in O(1) space: first row and first column are the marker arrays; wipe those two lines last.""",
        "alternatives": """Two extra boolean arrays of length m and n is simpler and usually what you code first. Constant space is the follow-up.""",
    },
    24: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()
""",
        "plain": """Rotate an n by n matrix 90 degrees clockwise, in place. The element at (i, j) should land at (j, n-1-i). You may not allocate a second matrix.""",
        "pattern": """A clockwise quarter-turn is the composition of transpose and reverse-each-row. Transpose swaps (i, j) with (j, i). Reversing a row then sends that element to the mirrored column, which is exactly (j, n-1-i).""",
        "brute": """Allocate an n by n buffer and write matrix[j][n-1-i] = matrix[i][j], then copy back. Clear, linear extra space, usually rejected. Layer-by-layer four-way swaps also work in place without naming transpose.""",
        "brute_complexity": ("O(n^2)", "O(n^2)"),
        "optimal": """First transpose: for i < j, swap matrix[i][j] with matrix[j][i]. The main diagonal stays. Then reverse every row in place. Two tight nested loops plus n reversals, all O(1) extra memory.""",
        "why": """Matrix multiplication by the permutation that sends e_i to e_{n-1-i} after a transpose is the clockwise rotation. You do not need that language in an interview; you need the coordinate identity (i, j) -> (j, i) -> (j, n-1-i). Because transpose is an involution done by swaps, and row reverse is in-place, the composition never needs a copy. Counterclockwise would be transpose then reverse columns, or reverse rows then transpose.""",
        "walkthrough": """Start with [[10, 11, 12], [13, 14, 15], [16, 17, 18]]. Transpose swaps 11/13, 12/16, 15/17 and leaves the diagonal, giving [[10, 13, 16], [11, 14, 17], [12, 15, 18]]. Reverse each row: [[16, 13, 10], [17, 14, 11], [18, 15, 12]]. Check one mapping: 12 was (0, 2) and should go to (2, 2); it sits at the bottom-right after both steps.""",
        "complexity": ("O(n^2)", "O(1)"),
        "edges": [
            "1x1 matrix, a no-op",
            "2x2, where every off-diagonal swap and reverse is visible",
            "n odd, so a center cell stays put",
            "Already symmetric, so transpose does nothing and only the reverses matter",
        ],
        "mistakes": [
            "Transposing the full square including j <= i, which swaps twice and undoes the transpose",
            "Reversing rows first, which produces a counterclockwise rotation if you still transpose after",
            "Allocating a new matrix after promising in-place",
            "Rotating layers but using n-i instead of n-1-i",
        ],
        "takeaway": """Clockwise 90 degrees in place: transpose, then reverse each row.""",
        "alternatives": """For each layer k, cycle the four edges with a temporary: top -> right -> bottom -> left. Same O(1) space, more index arithmetic.""",
    },
    25: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        order: List[int] = []
        while top <= bottom and left <= right:
            for col in range(left, right + 1):
                order.append(matrix[top][col])
            top += 1
            for row in range(top, bottom + 1):
                order.append(matrix[row][right])
            right -= 1
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    order.append(matrix[bottom][col])
                bottom -= 1
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    order.append(matrix[row][left])
                left += 1
        return order
""",
        "plain": """Walk a matrix in clockwise spiral order, starting at the top-left, and return the values in the order you visit them. Every cell is visited once. The matrix need not be square.""",
        "pattern": """Four shrinking bounds: top, bottom, left, right. Each layer peels top row left-to-right, right column top-to-bottom, bottom row right-to-left, left column bottom-to-top, then the remaining rectangle is smaller by one on each side. Guard the last two legs so a single remaining row or column is not traversed twice.""",
        "brute": """Simulate with a visited matrix and a direction vector that turns right whenever the next step is out of bounds or already seen. Correct, but it spends O(mn) extra flags. The bound method stores only four integers.""",
        "brute_complexity": ("O(mn)", "O(mn)"),
        "optimal": """Initialize top=0, bottom=m-1, left=0, right=n-1. While the window is nonempty, append matrix[top][left..right] and increment top; append matrix[top..bottom][right] and decrement right; if top still <= bottom, append matrix[bottom][right..left] and decrement bottom; if left still <= right, append matrix[bottom..top][left] and increment left. Return the collected list.""",
        "why": """The unvisited region is always an axis-aligned rectangle. The clockwise perimeter of that rectangle is exactly the four segments above, and shrinking the opposite bound after each segment keeps the invariant. After a top pass, that row is done, so top moves down; otherwise the next right-column pass would reprint the corner. A one-row window would then try a bottom pass over the same cells unless you re-check top <= bottom; the symmetric check protects a one-column window.""",
        "walkthrough": """Matrix [[11, 12, 13], [14, 15, 16], [17, 18, 19]]. Bounds (t0,b2,l0,r2). Top: 11,12,13 then t=1. Right: 16,19 then r=1. Bottom: 18,17 then b=1. Left: 14 then l=1. Window is the center. Top: 15 then t=2. Now t=2 > b=1, stop. Order: 11,12,13,16,19,18,17,14,15.""",
        "complexity": ("O(mn)", "O(1)"),
        "edges": [
            "A single row, where the bottom and left passes must be skipped",
            "A single column, where the right pass consumes everything",
            "1x1",
            "Wide rectangle vs tall rectangle",
            "2x3 and 3x2, which are the usual off-by-one traps",
        ],
        "mistakes": [
            "Omitting the top <= bottom / left <= right guards and duplicating the last row or column",
            "Using inclusive ranges incorrectly, especially the descending loops",
            "Shrinking all four bounds before the layer is finished",
            "Assuming the matrix is square",
        ],
        "takeaway": """Spiral order is a rectangle peel: four bounds, and skip the reverse legs when the window has collapsed to a line.""",
        "alternatives": """Direction array [(0,1),(1,0),(0,-1),(-1,0)] plus a visited set, turning when blocked. Same output, extra memory.""",
    },
    26: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        matrix = [[0] * n for _ in range(n)]
        top, bottom = 0, n - 1
        left, right = 0, n - 1
        num = 1
        while top <= bottom and left <= right:
            for col in range(left, right + 1):
                matrix[top][col] = num
                num += 1
            top += 1
            for row in range(top, bottom + 1):
                matrix[row][right] = num
                num += 1
            right -= 1
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    matrix[bottom][col] = num
                    num += 1
                bottom -= 1
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    matrix[row][left] = num
                    num += 1
                left += 1
        return matrix
""",
        "plain": """Build an n by n matrix filled with 1..n^2 in clockwise spiral order, starting at the top-left. Same geometry as reading a spiral, except you write the next integer instead of recording an existing value.""",
        "pattern": """Identical four-bound layer walk as spiral traversal. Allocate zeros, then fill the perimeter of the remaining square with consecutive integers. Because the target is square, the window stays square, but keep the same empty-window guards anyway so the center cell of odd n is written once.""",
        "brute": """Create the matrix and simulate a walking turtle with a visited grid and right-turn-on-block. Works, uses extra flags. You can also compute the coordinate of k with closed-form layer arithmetic; that is harder to get right than filling in order.""",
        "brute_complexity": ("O(n^2)", "O(n^2)"),
        "optimal": """matrix = n rows of n zeros. Bounds start at the full square, num starts at 1. Each layer: write left->right on top, top->bottom on right, right->left on bottom, bottom->top on left, incrementing num after every write. Stop when num would exceed n^2, which is the same moment the bounds cross. Return the matrix.""",
        "why": """The sequence 1..n^2 is just the visit order of spiralOrder on a blank grid. Filling in that order produces the unique matrix whose spiral reading is sorted. The bound invariant is unchanged: the unfilled region is always a concentric square. For odd n the last window is 1x1; the top pass writes the center and then top moves past bottom, so the reverse legs are skipped.""",
        "walkthrough": """n = 3. Empty 3x3, num=1, bounds (0,2,0,2). Top writes 1,2,3. Right writes 4,5. Bottom writes 6,7. Left writes 8. Bounds collapse to the center. Top writes 9. Bounds cross. Matrix is [[1, 2, 3], [8, 9, 4], [7, 6, 5]].""",
        "complexity": ("O(n^2)", "O(n^2)"),
        "edges": [
            "n = 1, the matrix [[1]]",
            "n even, no center cell",
            "n odd, center must be n^2 and written once",
            "n = 2, a single layer with all four legs",
        ],
        "mistakes": [
            "[[0] * n] * n, which aliases every row to the same list",
            "Copying spiralOrder but forgetting to increment num on every cell",
            "Using n instead of n-1 for the initial right/bottom bounds",
            "Claiming extra space is O(1) when the output matrix is O(n^2) (the extra working space is O(1))",
        ],
        "takeaway": """Spiral Matrix II is spiral read with a pen: same four bounds, write 1..n^2 in order.""",
        "alternatives": """Direction-vector turtle on a zero grid: write, step, turn right when the next cell is out of range or already nonzero. Handy if you already wrote that version for spiralOrder.""",
    },
    27: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        triangle: List[List[int]] = [[1]]
        for _ in range(numRows - 1):
            previous = triangle[-1]
            row = [1]
            for i in range(len(previous) - 1):
                row.append(previous[i] + previous[i + 1])
            row.append(1)
            triangle.append(row)
        return triangle
""",
        "plain": """Build the first numRows rows of Pascal's triangle. Row 0 is [1]. Every later row starts and ends with 1, and each interior entry is the sum of the two entries above it in the previous row.""",
        "pattern": """Dynamic programming on a jagged list: row k is determined entirely by row k-1. You never need binomial formulas or factorials. Map adjacent pairs of the previous row to the interior of the next.""",
        "brute": """Compute each entry independently as C(r, c) = r! / (c! (r-c)!). Factorials overflow naive integers in some languages and recompute overlapping work. Additive construction from the previous row is both safer and the definition of the triangle.""",
        "brute_complexity": ("O(numRows^3)", "O(numRows^2)"),
        "optimal": """Start with triangle = [[1]]. Repeat numRows-1 times: take previous = triangle[-1], build row = [1], then for each adjacent pair in previous append their sum, then append a closing 1. Push row. The newest row is always one longer than the previous.""",
        "why": """Pascal's identity C(r, c) = C(r-1, c-1) + C(r-1, c) is exactly 'two parents above'. The sentinels C(r, 0) = C(r, r) = 1 are the explicit 1s at both ends, so they do not need parents. Building left to right from an immutable previous row avoids reading a cell you have already overwritten, which is the usual bug in in-place variants.""",
        "walkthrough": """numRows = 5. Seed [[1]]. From [1] the only new row is [1, 1]. From [1, 1] the interior pair sums to 2, giving [1, 2, 1]. From that, pairs 1+2 and 2+1 give [1, 3, 3, 1]. Next pairs 1+3, 3+3, 3+1 give [1, 4, 6, 4, 1]. Five rows, done.""",
        "complexity": ("O(numRows^2)", "O(numRows^2)"),
        "edges": [
            "numRows = 1, just [[1]]",
            "numRows = 2, [[1], [1, 1]]",
            "Larger n where interior values grow quickly (Python ints are fine)",
            "The middle of an even-length row vs an odd-length row",
        ],
        "mistakes": [
            "Using one shared row object and appending it repeatedly, so every row alias-mutates",
            "Summing previous[i] with previous[i] instead of the neighbor",
            "Forgetting the closing 1, which shortens every row",
            "Starting the loop at numRows instead of numRows-1 and producing an extra row",
        ],
        "takeaway": """Pascal's triangle is previous-row DP: bookend 1s, interior sums of adjacent parents.""",
        "alternatives": """In-place rolling row: start [1], then from the right insert sums so you do not clobber parents. Good for the 'return only row k' sibling problem; here you need every row anyway.""",
    },
    28: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        write = m + n - 1
        i = m - 1
        j = n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[write] = nums1[i]
                i -= 1
            else:
                nums1[write] = nums2[j]
                j -= 1
            write -= 1
""",
        "plain": """nums1 has m real sorted values followed by n leftover slots. nums2 has n sorted values. Merge nums2 into nums1 so that nums1 becomes one sorted array of length m+n. Do it in place; the tail of nums1 is the spare buffer.""",
        "pattern": """Two-pointer merge, but fill from the back. The unused tail is empty space, so writing large values there cannot overwrite a value you still need. Compare the last unconsumed element of each array and place the winner at the current write index.""",
        "brute": """Copy nums2 into the tail of nums1 and sort the whole thing. Simple, n log n, wastes the fact that both runs are already sorted. Merging into a new array and copying back uses extra O(m+n) space.""",
        "brute_complexity": ("O((m + n) log (m + n))", "O(1)"),
        "optimal": """Set write = m+n-1, i = m-1, j = n-1. While nums2 still has items: if nums1 still has items and nums1[i] > nums2[j], write nums1[i] and decrement i; else write nums2[j] and decrement j. Decrement write every time. When j runs out, the remaining prefix of nums1 is already in place. When i runs out first, the loop keeps copying the rest of nums2.""",
        "why": """A standard forward merge would overwrite nums1's unconsumed head. The tail, by contrast, is vacant, and every write occupies a cell that is either vacant or already copied out. The invariant is: indices i and j are the largest not-yet-placed values, and everything after write is the final merged suffix. Picking the larger of nums1[i] and nums2[j] extends that suffix correctly because both inputs are sorted ascending.""",
        "walkthrough": """nums1 = [1, 4, 7, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3. Compare 7 and 6: write 7 at index 5. Compare 4 and 6: write 6 at 4. Compare 4 and 5: write 5 at 3. Compare 4 and 2: write 4 at 2. Compare 1 and 2: write 2 at 1. j is done. nums1 is [1, 2, 4, 5, 6, 7].""",
        "complexity": ("O(m + n)", "O(1)"),
        "edges": [
            "n = 0, nums1 already finished",
            "m = 0, copy all of nums2 into nums1",
            "Every nums2 value larger than every nums1 value",
            "Every nums2 value smaller, so the original m values shift to the tail",
            "Duplicates across the two arrays",
        ],
        "mistakes": [
            "Merging from index 0 and clobbering nums1",
            "Looping while i >= 0 instead of while j >= 0, which may leave nums2 uncopied",
            "Using >= vs > incorrectly; either is fine for stability, but mixing them with the wrong branch copies the wrong side",
            "Forgetting that m and n are the logical lengths, not len(nums1) and len(nums2) in the comparison",
        ],
        "takeaway": """Merge two sorted arrays in place by filling nums1 from the back so the spare tail absorbs writes.""",
        "alternatives": """If extra memory is allowed, the textbook two-pointer merge into a new buffer is easier. Here the interviewer wants the backward write.""",
    },
    29: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        write = 0
        for value in nums:
            if value != val:
                nums[write] = value
                write += 1
        return write
""",
        "plain": """Delete every occurrence of val from nums in place and return the new logical length k. The first k slots must hold the kept values; order among them may change, and anything past k is ignored.""",
        "pattern": """Two pointers, one reader and one writer. The writer is the next free slot in the compacted prefix. Scan once; copy keepers forward and skip matches. The writer at the end is k.""",
        "brute": """Build a new list of non-val elements and copy it back. Extra space. Or pop matching indices from the right so you do not skip after a deletion, which is still quadratic if you pop from the middle.""",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": """write starts at 0. For each value in nums, if it is not val, assign nums[write] = value and increment write. Return write. Values equal to val are never copied, so they are overwritten by later keepers or left in the dirty suffix.""",
        "why": """The invariant is that nums[0:write] contains exactly the kept elements seen so far, in their original relative order. Each step either extends that prefix (when the current value is a keeper) or leaves it unchanged (when it equals val). After n steps the prefix is the full answer. Relative order is preserved even though the problem does not require it; that is a free property of the copy-forward scan.""",
        "walkthrough": """nums = [4, 1, 4, 2, 4, 3], val = 4. write=0. 4 skip. 1 copied to index 0, write=1. 4 skip. 2 copied to index 1, write=2. 4 skip. 3 copied to index 2, write=3. Return 3. Prefix is [1, 2, 3, ...].""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "val does not appear, so k equals the original length",
            "Every element is val, so k is 0",
            "val only at the front, only at the back, or alternating",
            "Single-element arrays",
            "Empty nums",
        ],
        "mistakes": [
            "Removing while iterating indices forward and skipping the element that slid into the current slot",
            "Returning the array instead of the new length",
            "Clearing the tail with zeros; the judge only reads the first k slots",
            "Using extra space after the problem asked for in-place",
        ],
        "takeaway": """Remove element is compact-in-place: a write index that only advances on keepers.""",
        "alternatives": """Swap-with-end: when nums[i] == val, swap with the last live element and shrink the live length, without incrementing i. That can reorder keepers, which this problem allows.""",
    },
    30: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def sortColors(self, nums: List[int]) -> None:
        low = 0
        mid = 0
        high = len(nums) - 1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -= 1
""",
        "plain": """The array contains only 0, 1, and 2. Sort it in place so all 0s come first, then 1s, then 2s. A full comparison sort works but ignores the tiny alphabet. One linear pass with a constant number of pointers is the expected answer.""",
        "pattern": """Dutch national flag, three pointers. The array is partitioned into 0s | 1s | unexplored | 2s. low is the first slot that is not yet known to be a 0, mid walks the unexplored region, high is the last slot that is not yet known to be a 2.""",
        "brute": """Count zeros, ones, and twos in one pass, then overwrite the array in a second pass. That is counting sort, linear and simple, but two passes. Python's sort is n log n and hides the ternary structure.""",
        "brute_complexity": ("O(n log n)", "O(1)"),
        "optimal": """low = 0, mid = 0, high = n-1. While mid <= high: if nums[mid] is 0, swap with nums[low] and increment both low and mid; if it is 1, just increment mid; if it is 2, swap with nums[high] and decrement high without incrementing mid, because the value that arrived from the right is still unexplored.""",
        "why": """Invariant: nums[0:low] are 0s, nums[low:mid] are 1s, nums[high+1:] are 2s, and nums[mid:high+1] is unknown. A 0 at mid belongs at low; swapping with low grows the 0-block, and the value that was at low was a 1 (or still mid itself at the start), so mid may advance. A 1 already sits in the middle block, so mid advances. A 2 belongs at high; after the swap, nums[mid] is a stranger from the 2-side, so mid stays. The unknown window shrinks every iteration, so the loop ends with a complete partition.""",
        "walkthrough": """nums = [1, 2, 0, 1, 2, 0, 1], low=0, mid=0, high=6. mid sees 1 -> mid=1. Sees 2, swap with high: [1, 1, 0, 1, 2, 0, 2], high=5. mid still 1, now a 1 -> mid=2. Sees 0, swap with low: [0, 1, 1, 1, 2, 0, 2], low=1, mid=3. Sees 1 -> mid=4. Sees 2, swap with high: [0, 1, 1, 1, 0, 2, 2], high=4. mid sees 0, swap with low: [0, 0, 1, 1, 1, 2, 2], low=2, mid=5. mid > high, stop.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Already sorted, including all zeros or all twos",
            "No 1s, only 0s and 2s",
            "No 0s, or no 2s",
            "Single element",
            "Alternating 0 and 2, which exercises the 'do not advance mid on a 2-swap' rule",
        ],
        "mistakes": [
            "Incrementing mid after swapping a 2, which skips the value that just arrived from high",
            "Using mid < high instead of mid <= high and leaving the last unknown cell",
            "Swapping 0 with low but forgetting to increment low, so the 0-block does not grow",
            "Three nested loops or two counting passes after the interviewer asked for one pass",
        ],
        "takeaway": """Sort colors is the Dutch flag: three pointers, and a 2-swap does not advance mid.""",
        "alternatives": """Two-pass counting sort is acceptable if one-pass is not required. Two separate partitions (gather 0s, then gather 1s) is also linear but touches the array more.""",
    },
}
