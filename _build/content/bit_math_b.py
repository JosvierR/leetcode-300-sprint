"""Content for sprints 286-300."""

PROBLEMS = {
    286: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def computeArea(
        self,
        ax1: int,
        ay1: int,
        ax2: int,
        ay2: int,
        bx1: int,
        by1: int,
        bx2: int,
        by2: int,
    ) -> int:
        area_a = (ax2 - ax1) * (ay2 - ay1)
        area_b = (bx2 - bx1) * (by2 - by1)
        overlap_width = max(0, min(ax2, bx2) - max(ax1, bx1))
        overlap_height = max(0, min(ay2, by2) - max(ay1, by1))
        return area_a + area_b - overlap_width * overlap_height
""",
        "plain": """Two axis-aligned rectangles are given by opposite corners: bottom-left and top-right. Return the area of their union, counting overlapping region only once. Disjoint rectangles simply add; if they overlap, the intersection rectangle must be subtracted so that patch is not billed twice.""",
        "pattern": """Inclusion-exclusion on areas: |A union B| = |A| + |B| - |A intersect B|. For axis-aligned boxes the intersection is another box whose width is the overlap of the x-intervals and whose height is the overlap of the y-intervals. A negative projected overlap means the intervals miss, so clamp each dimension with max(0, ...).""",
        "brute": """Rasterize both rectangles onto a grid of unit squares and mark occupied cells, then count. Coordinates can span billions, so the grid is impossible. Sweeping all four vertical edges and integrating horizontal coverage also works but is heavy machinery for two rectangles.""",
        "brute_complexity": ("O((X span) * (Y span))", "O(1)"),
        "optimal": """Compute each rectangle's area from (right - left) * (top - bottom). The overlap width is min(right edges) - max(left edges); the overlap height is min(top edges) - max(bottom edges). Clamp both with max(0, ...) so a miss contributes zero instead of a negative 'area'. Subtract the product from the sum of the two areas.""",
        "why": """On the real line, two closed intervals [p, q] and [r, s] overlap in a segment of length max(0, min(q, s) - max(p, r)). An axis-aligned rectangle is a product of an x-interval and a y-interval, so the intersection is the product of those two 1D overlaps. Inclusion-exclusion then converts two areas and one intersection into the union without double-counting. Clamping is the geometric statement 'no overlap in this axis means empty intersection'.""",
        "walkthrough": """A is (0, 0) to (3, 2), area 6. B is (1, -1) to (4, 1), area 6. Overlap x: min(3, 4) - max(0, 1) = 2. Overlap y: min(2, 1) - max(0, -1) = 1. Union 6 + 6 - 2 = 10. If B were (5, 0) to (6, 1), overlap width is min(3, 6) - max(0, 5) = -2, clamped to 0, so the union is just 6 + 1 = 7.""",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "Rectangles that miss on x, on y, or on both",
            "One rectangle completely inside the other",
            "Shared edge or corner (overlap area 0, which is correct)",
            "Negative coordinates and rectangles that cross the origin",
            "Identical rectangles, union equals one copy",
        ],
        "mistakes": [
            "Forgetting to clamp, so a miss subtracts a negative product and inflates the answer",
            "Using max of the rights minus min of the lefts, which is a bounding box, not an intersection",
            "Subtracting overlap only from one rectangle instead of from the sum",
            "Assuming the first pair of coordinates is always bottom-left without using min/max on each axis",
        ],
        "takeaway": """Union of two axis-aligned rectangles is inclusion-exclusion: add both areas, subtract overlap whose width and height are each max(0, interval overlap).""",
        "alternatives": """A line sweep with a segment tree is the n-rectangle generalization. For n = 2 the closed-form overlap is the interview answer.""",
    },
    287: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isUgly(self, n: int) -> bool:
        if n <= 0:
            return False
        for prime in (2, 3, 5):
            while n % prime == 0:
                n //= prime
        return n == 1
""",
        "plain": """An ugly number is a positive integer whose only prime factors are 2, 3, and 5. 1 is ugly (empty product of those primes). Zero and every negative integer are not ugly. Decide whether n belongs to that set.""",
        "pattern": """Peel allowed prime factors. If a positive integer is of the form 2^a * 3^b * 5^c, repeatedly dividing out 2, then 3, then 5 must leave 1. Any leftover greater than 1 is some other prime factor.""",
        "brute": """Factor n completely with trial division up to sqrt(n) and check that every prime factor is in {2, 3, 5}. Correct but slower than dividing only the three allowed primes.""",
        "brute_complexity": ("O(sqrt(n))", "O(1)"),
        "optimal": """Reject n <= 0 immediately. Then, for each of 2, 3, and 5, divide n by that prime for as long as it divides evenly. After the three loops, n is ugly exactly when the leftover is 1.""",
        "why": """Unique factorization: stripping every factor of 2, 3, and 5 leaves the product of the remaining primes. That product is 1 if and only if there were no remaining primes. Non-positive integers are outside the definition, so they are a gate at the front rather than a special case inside the loop (negatives are not divisible down to 1 by positive primes in this scheme).""",
        "walkthrough": """n = 90. Divide by 2 -> 45. 45 is not even. Divide by 3 -> 15 -> 5. Divide by 5 -> 1. Return True. n = 14. Divide by 2 -> 7. 7 is not divisible by 3 or 5, leftover 7, False. n = 0 and n = -6 both fail the n <= 0 check before any division.""",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "n = 1, which is ugly",
            "n <= 0",
            "A pure power of 2, 3, or 5",
            "A number whose leftover is a larger prime such as 7 or 11",
            "INT_MIN-scale negatives if the language uses 32-bit ints",
        ],
        "mistakes": [
            "Treating 0 or negatives as ugly because a later loop never runs",
            "Dividing each prime at most once, missing 12 = 2*2*3",
            "Checking divisibility by 2, 3, 5 once and returning True without reducing to 1",
            "Using / instead of // and turning n into a float",
        ],
        "takeaway": """Ugly numbers are 2^a 3^b 5^c: divide those primes out and test that 1 remains; non-positives are false.""",
        "alternatives": """You can divide in any order or keep a while n > 1 loop that tries 2, 3, 5 at each step. Same bound; grouping by prime is clearer.""",
    },
    288: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        return 1 + (num - 1) % 9
""",
        "plain": """Repeatedly replace a non-negative integer by the sum of its decimal digits until a single digit remains. That single digit is the digital root. Return it without being required to simulate every addition if a closed form is available.""",
        "pattern": """Digital root in base 10. The value is congruent to num modulo 9, except that multiples of 9 map to 9 rather than 0 (unless the number itself is 0). The formula 1 + (num - 1) % 9 encodes that exception cleanly.""",
        "brute": """While num has at least two digits, replace it by the sum of its digits: peel num % 10 and num //= 10. Repeat until num < 10. Correct and easy to code; the number of rounds is tiny because each pass shrinks a d-digit number to at most 9d.""",
        "brute_complexity": ("O(log num)", "O(1)"),
        "optimal": """If num is 0, return 0. Otherwise return 1 + (num - 1) % 9. This is the digital-root formula: it sends 1..9 to themselves, 10 to 1, 18 to 9, 19 to 1, and so on, matching repeated digit sums.""",
        "why": """A number equals the sum of its digits modulo 9, because 10^k ≡ 1 (mod 9). Iterating digit sum therefore preserves the residue class modulo 9. The unique value in 1..9 with that residue is the digital root, with 0 reserved for the number 0. Shifting by (num - 1) % 9 maps residues 1..9 onto 0..8 and then adding 1 restores 1..9, so multiples of 9 become 9 instead of 0.""",
        "walkthrough": """num = 38. Formula: 1 + 37 % 9 = 1 + 1 = 2. Loop check: 3+8=11, 1+1=2. num = 9: 1 + 8 % 9 = 9, not 0. num = 0 stays 0. num = 99: 1 + 98 % 9 = 1 + 8 = 9, matching 9+9=18 then 1+8=9.""",
        "complexity": ("O(1)", "O(1)"),
        "edges": [
            "0, whose digital root is 0 not 9",
            "Single-digit inputs 1 through 9, which must be unchanged",
            "Multiples of 9 such as 9, 18, 99",
            "Large inputs where a naive loop is still fine but the formula is O(1)",
        ],
        "mistakes": [
            "Returning num % 9, which maps 9, 18, 27 to 0",
            "Forgetting the num == 0 special case when using 1 + (num - 1) % 9 without the guard (the formula actually handles 0, but interviewers expect you to name the 0 vs 9 distinction)",
            "Simulating digit sums with strings in a way that hides the modulo-9 invariant",
        ],
        "takeaway": """Digital root is 1 + (n - 1) % 9 for n > 0, and 0 for n = 0: modulo 9 with multiples of 9 sent to 9.""",
        "alternatives": """The explicit loop that sums digits until a single digit remains is acceptable and easier to invent under pressure. `num % 9 or (9 if num else 0)` is the same formula with a different zero-handling shape.""",
    },
    289: {
        "imports": "import random\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def __init__(self, w: List[int]):
        self.prefix: List[int] = []
        running = 0
        for weight in w:
            running += weight
            self.prefix.append(running)
        self.total = running

    def pickIndex(self) -> int:
        target = random.randint(1, self.total)
        lo, hi = 0, len(self.prefix) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if self.prefix[mid] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo
""",
        "plain": """You are given positive integer weights. Each call to pickIndex should return an index i with probability proportional to w[i]. Construction can preprocess; picks will be called many times, so each pick should be fast.""",
        "pattern": """Turn weights into a cumulative distribution, then sample a uniform integer in [1, total] and binary-search the first prefix that is at least that sample. Prefix sums convert relative weights into contiguous ranges on the number line; lower-bound search maps a dart throw onto an index.""",
        "brute": """On every pick, walk the array, subtracting weights from a random integer, or build a giant list that repeats each index w[i] times and choose uniformly. The expanded list uses space equal to the sum of weights, which can be huge.""",
        "brute_complexity": ("O(n) per pick", "O(sum(w))"),
        "optimal": """In __init__, build prefix[i] = w[0] + ... + w[i] and store total = prefix[-1]. On pickIndex, draw target uniformly from 1 through total. Binary-search for the leftmost index whose prefix is >= target (standard lower bound: if prefix[mid] < target, discard mid and the left; else shrink hi to mid). That index is the sampled bucket.""",
        "why": """Index i owns the half-open integer range (prefix[i-1], prefix[i]] with prefix[-1] treated as 0. Those ranges partition 1..total and have lengths w[i], so a uniform target lands in i with probability w[i] / total. Prefix is strictly increasing (weights are positive), so the lower bound is unique and binary search is valid.""",
        "walkthrough": """w = [1, 3, 2] gives prefix [1, 4, 6], total 6. Target 1 maps to index 0. Targets 2, 3, 4 map to index 1 (first prefix >= target is 4). Targets 5, 6 map to index 2. Search for target 4: lo=0, hi=2, mid=1, prefix[1]=4 is not < 4 so hi=1; mid=0, prefix[0]=1 < 4 so lo=1; lo==hi==1.""",
        "complexity": ("O(n) build, O(log n) per pick", "O(n)"),
        "edges": [
            "Single weight, pickIndex always returns 0",
            "A very large weight next to a weight of 1, so the distribution is skewed",
            "Many picks; the RNG must be independent each call",
        ],
        "mistakes": [
            "Sampling 0..total-1 but comparing against inclusive prefixes that start at w[0], off by one",
            "Upper-bound vs lower-bound mixup: using prefix[mid] <= target and moving lo the wrong way",
            "Linear scan after paying for prefix sums, which wastes the preprocessing",
            "Mutating the weight array in place when the caller still needs it",
        ],
        "takeaway": """Weighted random index: prefix sums make ranges, then lower-bound binary search maps a uniform dart onto those ranges.""",
        "alternatives": """`bisect.bisect_left(self.prefix, target)` is the same lower bound. Alias sampling builds two tables and then picks in O(1), which is overkill unless pick volume is extreme.""",
    },
    290: {
        "imports": "import random",
        "helpers": "",
        "code": """class RandomizedSet:
    def __init__(self):
        self.values: list[int] = []
        self.index_of: dict[int, int] = {}

    def insert(self, val: int) -> bool:
        if val in self.index_of:
            return False
        self.index_of[val] = len(self.values)
        self.values.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.index_of:
            return False
        idx = self.index_of[val]
        last = self.values[-1]
        self.values[idx] = last
        self.index_of[last] = idx
        self.values.pop()
        del self.index_of[val]
        return True

    def getRandom(self) -> int:
        return random.choice(self.values)
""",
        "plain": """Implement a set that inserts a value, removes a value, and returns a uniformly random current element, each in average O(1). Insert and remove report whether the value was absent (insert) or present (remove).""",
        "pattern": """Array plus hash map. The array gives O(1) uniform random access; the map stores each value's index so insert/lookup/delete can find it in O(1) average. Deletion is swap-with-last then pop, the standard O(1) array remove when order does not matter.""",
        "brute": """A Python set inserts and removes in average O(1) but cannot pick a random element without converting to a list in O(n). A list alone can pick randomly in O(1) but needs a linear scan to insert-if-absent or remove.""",
        "brute_complexity": ("O(n) for getRandom or for remove", "O(n)"),
        "optimal": """Store values in a list and a dict from value to index. insert: if already in the dict, return False; else append and record the new index. remove: if missing, return False; else overwrite the hole with the last element, update that element's index, pop the tail, and delete the removed key. getRandom: random.choice on the list. When the removed value is already last, the overwrite is a no-op and the subsequent delete still drops it.""",
        "why": """Uniformity needs equal-probability access to every live element; a compact array of size n is exactly that. The map restores O(1) location of an arbitrary value. Swap-remove keeps the array compact without shifting: the last element moves into the gap, so every index stays valid except the one being deleted. Update the moved element's map entry before deleting the old key so a self-move (removing the last element) does not resurrect a deleted key.""",
        "walkthrough": """insert 10 -> list [10], map {10:0}. insert 20 -> [10, 20], {10:0, 20:1}. insert 30 -> [10, 20, 30]. remove 10: idx 0, last is 30, list becomes [30, 20, 30] then pop -> [30, 20], map {20:1, 30:0} after assigning 30 to index 0 and deleting 10. getRandom chooses uniformly from [30, 20]. Removing 20 next: swap 30 into index 1 (already there), pop, delete 20 -> [30].""",
        "complexity": ("O(1) average per operation", "O(n)"),
        "edges": [
            "insert of a duplicate must return False and not grow the list",
            "remove of a missing value must return False",
            "remove of the last remaining element",
            "remove of the last index vs an interior index (swap-remove)",
            "getRandom on a singleton set",
        ],
        "mistakes": [
            "Deleting the map entry before updating the swapped element's index when they are the same value, or updating after delete in the wrong order",
            "Using list.remove, which is O(n)",
            "Leaving a hole in the array so getRandom can return a deleted value",
            "Forgetting to update the swapped element's index, so a later remove of that element hits the wrong slot",
        ],
        "takeaway": """O(1) insert/delete/random on a set is a list for sampling plus a dict of indices, with swap-remove to delete.""",
        "alternatives": """A dict from value to True plus `random.choice(list(dict))` is simpler but getRandom becomes O(n). Not acceptable under the complexity constraint.""",
    },
    291: {
        "imports": "import random\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def __init__(self, nums: List[int]):
        self.original = list(nums)
        self.nums = list(nums)

    def reset(self) -> List[int]:
        self.nums = list(self.original)
        return self.nums

    def shuffle(self) -> List[int]:
        n = len(self.nums)
        for i in range(n):
            j = random.randrange(i, n)
            self.nums[i], self.nums[j] = self.nums[j], self.nums[i]
        return self.nums
""",
        "plain": """Hold an array, return a new random permutation of it on shuffle, and restore the original order on reset. Each permutation of the current original should be equally likely. The constructor receives the original; later shuffles must not lose the ability to reset.""",
        "pattern": """Fisher-Yates (Knuth) shuffle. Walk i from 0 to n-1 and swap nums[i] with a uniformly chosen index in [i, n-1]. That produces a uniform random permutation in place. Keep a copy of the constructor input so reset can clone it back.""",
        "brute": """Generate all n! permutations, store them, and pick one. Factorial time and space. Repeatedly sampling random indices without the suffix restriction also fails uniformity (some permutations would be more likely than others).""",
        "brute_complexity": ("O(n!)", "O(n!)"),
        "optimal": """Store original as a defensive copy. reset replaces nums with a fresh copy of original and returns it. shuffle runs Fisher-Yates on nums: at step i, j is drawn from randrange(i, n), then swap i with j. Return nums. Working on a copy of original at the start of shuffle is also fine; mutating the working array is enough if reset always recopies original.""",
        "why": """After i elements are fixed, every remaining value is equally likely to land at position i because j is uniform in the unfixed suffix. By induction, each of the n! permutations has probability 1/n!. Reset is independent of how many shuffles happened: original is never mutated. Copying in the constructor avoids aliasing the caller's list.""",
        "walkthrough": """nums = [10, 20, 30]. Fisher-Yates on the working copy: i=0, suppose j=2, swap -> [30, 20, 10]. i=1, j=1, no change. i=2, j=2, done. reset recopies original -> [10, 20, 30]. A later shuffle starts from that restored array. The constructor copy is never mutated, so reset always matches the input given at construction.""",
        "complexity": ("O(n) per shuffle/reset", "O(n)"),
        "edges": [
            "Single-element array, shuffle is a no-op",
            "Array with duplicate values; permutations of positions still must be uniform",
            "reset after several shuffles must match the constructor input exactly",
            "Empty array if allowed",
        ],
        "mistakes": [
            "Drawing j from [0, n-1] instead of [i, n-1], which biases the distribution",
            "Mutating original so reset cannot recover the constructor input",
            "Returning the same list object the caller later mutates without copying in the constructor",
            "Using random.shuffle on original itself",
        ],
        "takeaway": """Uniform shuffle is Fisher-Yates: swap i with a random index in the unfixed suffix, and keep an untouched original for reset.""",
        "alternatives": """`random.shuffle` on a copy of original is Fisher-Yates in the standard library. Implementing the loop by hand is what interviews usually want.""",
    },
    292: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        acc = 0
        for ch in s:
            acc ^= ord(ch)
        for ch in t:
            acc ^= ord(ch)
        return chr(acc)
""",
        "plain": """String t is string s after one extra character has been inserted anywhere. Characters may repeat. Return that extra character.""",
        "pattern": """XOR cancellation. A value XOR itself is 0, and 0 XOR x is x. XOR every character code of s and of t; every original letter appears twice and dies, the inserted letter appears once and remains.""",
        "brute": """Count frequencies in s and in t (maps or 26-length arrays) and return the letter whose count is one higher in t. Sorting both and scanning for the first mismatch also works.""",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": """Initialize an integer accumulator to 0. XOR in ord(ch) for every character of s, then of t. The leftover integer is the extra character's code; convert with chr. Order does not matter; one loop over s + t is the same.""",
        "why": """XOR is commutative, associative, and its own inverse. The multiset of characters in s appears in t plus one extra symbol. Pairing each s-character with a matching t-character cancels those bits; the unpaired code is the answer. Working on integer codes is enough because the alphabet is ordinary characters.""",
        "walkthrough": """s = 'abcd', t = 'cabed'. XOR stream a,b,c,d,c,a,b,e,d. Pairs a,b,c,d cancel, leftover is e. If the extra letter were a duplicate, s = 'a', t = 'aa', the two a's from t and one from s leave a single a.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "s empty, t is a single character",
            "Extra character is a duplicate of one already in s",
            "Extra character sits at the front, middle, or end of t",
        ],
        "mistakes": [
            "Using a set, which collapses duplicates and fails on 'a' vs 'aa'",
            "Subtracting sums of codes without considering that the extra character's code is what you want—that actually works, but overflow worries appear in fixed-width languages; XOR avoids the sum",
            "Comparing sorted strings and returning the last character of t without checking the first mismatch index",
        ],
        "takeaway": """The extra character is the XOR of all codes in s and t: paired letters cancel, the new one remains.""",
        "alternatives": """`chr(sum(map(ord, t)) - sum(map(ord, s)))` or two 26-bucket counts. XOR is the bit-trick version and uses constant extra space without large intermediate sums.""",
    },
    293: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        xor = x ^ y
        distance = 0
        while xor:
            xor &= xor - 1
            distance += 1
        return distance
""",
        "plain": """The Hamming distance of two non-negative integers is how many bit positions differ in their binary representations. Count those differing bits.""",
        "pattern": """XOR highlights differences: a bit in x^y is 1 exactly where x and y disagree. Then count set bits (Brian Kernighan: repeatedly clear the lowest set bit with n &= n - 1).""",
        "brute": """Shift through 32 (or 64) bit positions and compare (x >> i) & 1 to (y >> i) & 1. Fine for fixed width; still linear in word size.""",
        "brute_complexity": ("O(word size)", "O(1)"),
        "optimal": """Compute xor = x ^ y. While xor is nonzero, do xor &= xor - 1 and increment a counter. Each iteration destroys one set bit, so the loop runs once per differing bit rather than once per bit position.""",
        "why": """x ^ y is the bitwise difference mask. n - 1 flips all bits through the lowest 1 of n, so n & (n - 1) zeros that 1 and leaves the higher ones. Starting from the difference mask, the number of times you can apply that operation is the popcount, which is the Hamming distance.""",
        "walkthrough": """x = 1 (0001), y = 4 (0100). XOR is 0101, two bits. First n &= n-1: 0101 & 0100 = 0100. Second: 0100 & 0011 = 0. Distance 2. x = y yields XOR 0 and distance 0 immediately.""",
        "complexity": ("O(number of 1-bits in x^y)", "O(1)"),
        "edges": [
            "x == y, distance 0",
            "One value 0, distance is the popcount of the other",
            "Values that differ only in the high bit",
        ],
        "mistakes": [
            "Counting bits of x and of y separately and subtracting, which is not a distance (11 vs 00 vs 10)",
            "Using n & 1 and n >>= 1 but forgetting that Python ints are unbounded, so you must stop at n == 0 not after 32 steps if you want correctness for large ints",
            "Returning the XOR value itself instead of its popcount",
        ],
        "takeaway": """Hamming distance is popcount of XOR; Kernighan's n &= n-1 counts the 1-bits without scanning zeros.""",
        "alternatives": """`bin(x ^ y).count('1')` or `int.bit_count()` on 3.10+. The Kernighan loop is the portable interview form.""",
    },
    294: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        shift = 0
        while left != right:
            left >>= 1
            right >>= 1
            shift += 1
        return left << shift
""",
        "plain": """Given two non-negative integers left <= right, compute the bitwise AND of every integer in the closed range [left, right]. The range can be long, so you cannot loop from left to right.""",
        "pattern": """Common binary prefix. AND across a range zeros any bit that flips at least once inside the range. Bits that never flip are the shared prefix of left and right. Shift both right until they become equal; the discarded bits were the ones that differed. Shift that common value back.""",
        "brute": """Initialize answer = left and AND every integer through right. Correct but linear in (right - left), which can be 2^31.""",
        "brute_complexity": ("O(right - left)", "O(1)"),
        "optimal": """While left != right, right-shift both and count the shifts. When they match, they are the common prefix. Left-shift that value by the same count, filling the discarded positions with zeros (those bits cannot survive a full-range AND).""",
        "why": """If left and right differ, there is some bit position where they disagree; every bit to the right of the highest differing bit takes on both 0 and 1 across the range (the range is a contiguous block of integers). Those lower bits AND to 0. Shifting until left == right peels exactly those unstable bits. The remaining prefix is constant on [left, right], so it survives the AND. Equivalently, as long as left < right, n & (n-1) on the high end clears the lowest set bit of right and jumps toward left; repeating until right <= left yields the same common prefix.""",
        "walkthrough": """left = 5 (0101), right = 7 (0111). Shift once: 0010 and 0011. Shift again: 0001 and 0001. Two shifts, result 0001 << 2 = 4. Check: 5 & 6 & 7 = 4. If left == right, the loop never runs and the answer is that number.""",
        "complexity": ("O(bit width)", "O(1)"),
        "edges": [
            "left == right, answer is left",
            "Range that crosses a power of two, such as [7, 8], whose AND is 0",
            "left = 0, any right, AND is 0",
            "Full 32-bit span",
        ],
        "mistakes": [
            "Looping the range, which TLE on large gaps",
            "ANDing only left and right, missing that numbers in the middle can still zero extra bits (5 & 7 is 5, but 5 & 6 & 7 is 4)",
            "Shifting back the wrong count or using arithmetic shift ideas from signed languages",
        ],
        "takeaway": """Range AND is the common prefix of the endpoints: shift until the two numbers match, then shift zeros back in.""",
        "alternatives": """Brian Kernighan on the right endpoint: while left < right, right &= right - 1. When the loop ends, right is the AND of the range. Same idea, clears trailing ones of the high end until it sits inside the common prefix.""",
    },
    295: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        lo = 0
        hi = int(c**0.5)
        while lo <= hi:
            total = lo * lo + hi * hi
            if total == c:
                return True
            if total < c:
                lo += 1
            else:
                hi -= 1
        return False
""",
        "plain": """Decide whether a non-negative integer c is a sum of two squares of integers, including 0. Order does not matter and a square may be used twice (1^2 + 1^2 = 2).""",
        "pattern": """Two pointers on the monotone sequence of squares. Candidates for the smaller root start at 0; the larger root starts at floor(sqrt(c)). The pair-sum of squares is increasing in lo and decreasing in hi, so the usual sorted two-sum move applies.""",
        "brute": """For a from 0 to sqrt(c), test whether c - a*a is a perfect square by an inner loop or a floating sqrt-and-square check. The inner loop is quadratic in sqrt(c); the sqrt check is acceptable but needs care with floating error on large c.""",
        "brute_complexity": ("O(c)", "O(1)"),
        "optimal": """Set lo = 0 and hi = floor(sqrt(c)). While lo <= hi, compare lo^2 + hi^2 to c. Equal: return True. Too small: increment lo (need a larger small square). Too big: decrement hi. If the pointers cross, no pair exists. Using integer arithmetic for the sum avoids float error; hi can be computed with int(c**0.5) or a small integer sqrt loop.""",
        "why": """If a solution a^2 + b^2 = c with 0 <= a <= b exists, then b <= sqrt(c). The pointer pair (lo, hi) starts at the extreme corners of that triangle. When the sum is short, every remaining pair with this hi and a smaller lo is even shorter, so lo must grow. When the sum is long, this lo with any larger hi is even longer, so hi must shrink. The invariant is: if a solution remains, it still sits in [lo, hi].""",
        "walkthrough": """c = 50. hi = 7 because 7^2=49. lo=0, 0+49=49 < 50, lo=1. 1+49=50, True (1^2 + 7^2). c = 3: hi=1, 0+1=1 < 3, lo=1, 1+1=2 < 3, lo=2 > hi, False. c = 0: lo=hi=0, 0+0=0, True.""",
        "complexity": ("O(sqrt(c))", "O(1)"),
        "edges": [
            "c = 0, 0^2 + 0^2",
            "c perfect square, a = 0 and b = sqrt(c)",
            "c = 2, 1^2 + 1^2",
            "Large c near 2^31 - 1, where lo*lo + hi*hi must not overflow in fixed-width languages (Python is fine)",
        ],
        "mistakes": [
            "Using lo < hi and missing a = b cases such as 2 = 1+1",
            "Computing hi with float sqrt and rounding the wrong way so 50's 7 becomes 6",
            "Checking only a from 0 to sqrt(c/2) but dropping the a = 0 column",
            "Overflowing 32-bit multiplication when squaring hi",
        ],
        "takeaway": """Sum of two squares is two-sum on the sorted list of squares, pointers at 0 and floor(sqrt(c)).""",
        "alternatives": """Fermat's theorem on sums of two squares: c is a sum of two squares iff every prime of the form 4k+3 has even exponent in c. Factoring c is another O(sqrt(c)) method and is worth mentioning; the two-pointer scan is easier to implement correctly in an interview.""",
    },
    296: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isNumber(self, s: str) -> bool:
        s = s.strip()
        if not s:
            return False
        seen_digit = False
        seen_dot = False
        seen_exp = False
        for i, ch in enumerate(s):
            if ch.isdigit():
                seen_digit = True
            elif ch in "+-":
                if i > 0 and s[i - 1] not in "eE":
                    return False
            elif ch == ".":
                if seen_dot or seen_exp:
                    return False
                seen_dot = True
            elif ch in "eE":
                if seen_exp or not seen_digit:
                    return False
                seen_exp = True
                seen_digit = False
            else:
                return False
        return seen_digit
""",
        "plain": """Decide whether a string is a valid decimal number: optional leading and trailing spaces, optional sign, an integer or decimal significand, and an optional exponent (e or E plus an integer with optional sign). A significand needs at least one digit; a decimal point may sit before, after, or between digits, but only once and never after the exponent. An exponent, if present, needs its own digits.""",
        "pattern": """Linear scan with a handful of boolean flags that encode a DFA: seen_digit, seen_dot, seen_exp. Each character is a digit, a sign, a dot, an exponent marker, or illegal. The flags plus the previous character constrain where signs and dots may appear. After the exponent marker, seen_digit is reset so the exponent is forced to contain a digit.""",
        "brute": """Hand the string to a language-level float parser and catch exceptions. That accepts values this problem rejects (empty exponent, hex, infinity) depending on the language, so it is not a spec-faithful parser. A fully drawn DFA with named states is the other complete approach.""",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": """Strip ends. Reject the empty string. Scan: digits set seen_digit. A sign is legal only at index 0 or immediately after e/E. A dot is legal only if none was seen yet and we are still in the significand (not after exp). An e/E is legal only once and only after a significand digit; then clear seen_digit. Any other character fails. At the end, seen_digit must be True so both a lone '.' and a trailing 'e' fail.""",
        "why": """The language of valid numbers is regular. The flags are a compact state: whether the integer/fraction part already has a digit, whether a dot was used, whether we have entered the exponent, and whether the current section (significand vs exponent) already has a digit. Resetting seen_digit on 'e' switches the digit requirement onto the exponent without a second counter. Signs are not digits and must be pinned to section starts; a second sign in the same section has a previous character that is not e/E, so it is rejected.""",
        "walkthrough": """'2e10': digit, e (reset digit flag), digits -> True. ' -90e3 ': strip to '-90e3'; sign at 0, digits, e, digit -> True. '1e': e resets seen_digit, end with False. '.': dot, never a digit -> False. 'e3': e with seen_digit still False -> False. '+.': sign, dot, no digit -> False. '95a54e53': 'a' is illegal. Also '.1' True, '3.' True, '46.e3' True, '.e1' False (e before any digit), '3e+' False (sign after e but no digit), '99e2.5' False (dot after exp).""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Leading/trailing spaces around an otherwise valid number",
            "Significand that is only a dot, or sign plus dot, with no digit",
            "Exponent with a sign but no digits, or exponent with a decimal point",
            "Integer with a trailing dot ('3.') and fraction with a leading dot ('.1')",
            "Multiple signs, multiple dots, or letters inside the token",
            "Empty string or whitespace-only string",
        ],
        "mistakes": [
            "Allowing 'e3' because digits appear after e, forgetting the significand also needs a digit",
            "Leaving seen_digit True across e, which wrongly accepts '1e'",
            "Allowing a dot after the exponent ('1e2.0')",
            "Treating '+' or '-' in the middle of digits as legal",
            "Using float(s) and accidentally accepting 'inf', 'nan', or blanks",
        ],
        "takeaway": """Valid-number parsing is a DFA: flags for digit/dot/exp, reset the digit flag at e, and require a digit when the scan ends.""",
        "alternatives": """An explicit state machine (start, signed_significand, integer, decimal, exp_start, exp_signed, exp_digits) with a transition table is the same parser, just more states. Regex can work but is harder to get complete and is usually banned or discouraged in interviews.""",
    },
    297: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator == 0:
            return "0"
        parts: list[str] = []
        if (numerator < 0) != (denominator < 0):
            parts.append("-")
        n = abs(numerator)
        d = abs(denominator)
        parts.append(str(n // d))
        remainder = n % d
        if remainder == 0:
            return "".join(parts)
        parts.append(".")
        seen: dict[int, int] = {}
        while remainder:
            if remainder in seen:
                idx = seen[remainder]
                parts.insert(idx, "(")
                parts.append(")")
                break
            seen[remainder] = len(parts)
            remainder *= 10
            parts.append(str(remainder // d))
            remainder %= d
        return "".join(parts)
""",
        "plain": """Convert a fraction numerator/denominator into a decimal string. If the fractional part repeats, wrap the repeating run in parentheses. Handle sign, a zero numerator, terminating decimals, and long repeating cycles. Python integers do not overflow, so you can take abs of both ends freely.""",
        "pattern": """Long division with a remainder map. The integer part is n // d. For the fraction, each step multiplies the remainder by 10, emits one digit, and keeps the new remainder. The same remainder appearing twice means the digit stream has entered a cycle; the map stores remainder -> index in the output so you can insert '(' at the cycle start and append ')'. """,
        "brute": """Compute the float quotient and stringify it. Floating point cannot represent repeating decimals exactly and rounds, so strings like 1/3 become '0.333333333333' without parentheses and eventually drift. Not acceptable.""",
        "brute_complexity": ("O(1) but wrong", "O(1)"),
        "optimal": """If numerator is 0, return '0' (no negative zero). Record '-' when the inputs have opposite signs. Work with abs values. Append the integer quotient. If the remainder is 0, stop. Otherwise append '.' and loop: if this remainder was already seen, insert '(' at the stored index and ')' at the end, then break. Else remember remainder -> current length of parts, multiply remainder by 10, append remainder // d, remainder %= d. Python's abs avoids the 32-bit overflow that bites C++ on INT_MIN.""",
        "why": """There are only d possible remainders (0..d-1). Remainder 0 terminates. A repeated nonzero remainder means the sequence of future digits is determined and will loop from the earlier occurrence. Recording the output index of each remainder's first appearance is exactly where the parenthesis must open. Sign is independent of the digit algorithm: the digit string is built from absolute values, then a prefix '-' is applied when the true quotient is negative.""",
        "walkthrough": """1/6: integer 0, remainder 1. Map 1->index after the dot. 10//6=1, rem 4. Map 4. 40//6=6, rem 4, already mapped: insert '(' before the 6, close -> '0.1(6)'. 1/2: remainder becomes 0 after emitting 5 -> '0.5'. 4/333: remainders 4,40,67,4,... digits 0,1,2 then remainder 4 repeats -> '0.(012)'. -50/8: negative sign, 50//8=6, remainders produce 25 -> '-6.25'. 0/7 -> '0'.""",
        "complexity": ("O(denominator) in the worst repeating length", "O(denominator)"),
        "edges": [
            "numerator 0",
            "Negative numerator, negative denominator, or both (double negative is positive)",
            "Terminating decimal such as 1/2, 1/5, 1/8",
            "Pure repeating such as 1/3, 1/6, 4/333",
            "Integer result with no decimal point",
            "Denominator with large prime factors, long cycle",
        ],
        "mistakes": [
            "Using float division",
            "Putting parentheses around the whole fractional part when only a suffix repeats (1/6 is 0.1(6) not 0.(16))",
            "Dropping the sign when the integer part is 0 (must be '-0.5' for -1/2)",
            "Inserting '(' at the wrong map index, off by one relative to the '.'",
            "In other languages, abs(INT_MIN) overflowing; Python does not",
        ],
        "takeaway": """Repeating decimals are long division plus a remainder-to-index map: a repeated remainder is where the parentheses open.""",
        "alternatives": """You can build the fractional digits in a separate list and slice at the cycle index instead of insert. Same map. Detecting terminating decimals first (denominator's primes after removing 2 and 5) is optional; the remainder-0 exit already handles them.""",
    },
    298: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def myAtoi(self, s: str) -> int:
        int_max = 2**31 - 1
        int_min = -(2**31)
        i = 0
        n = len(s)
        while i < n and s[i] == " ":
            i += 1
        if i == n:
            return 0
        sign = 1
        if s[i] in "+-":
            if s[i] == "-":
                sign = -1
            i += 1
        value = 0
        while i < n and s[i].isdigit():
            value = value * 10 + (ord(s[i]) - ord("0"))
            i += 1
        value *= sign
        if value < int_min:
            return int_min
        if value > int_max:
            return int_max
        return value
""",
        "plain": """Parse a 32-bit signed integer from a string the way classic atoi does: skip leading spaces, read an optional sign, then consume consecutive digits. Anything after the digit run is ignored. If there are no digits, the result is 0. Clamp into [−2^31, 2^31 − 1] rather than wrapping.""",
        "pattern": """Single-pass parser with an explicit state order: whitespace, sign, digits, stop. Clamp is a post-condition on the numeric value. In Python the accumulator can grow freely, then clip; in C++ you would detect overflow before multiplying by 10.""",
        "brute": """Regex out an optional sign and a digit run, convert with int(), then clamp. Hidden work and easy to accept illegal inner whitespace. A character-by-character scan is what the problem is testing.""",
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": """Advance i over spaces only (character ' ', not other unicode whitespace). If the next char is '+' or '-', record sign and advance once. Then while digits remain, value = value * 10 + digit. Stop at the first non-digit. Apply sign and clip to 32-bit signed range. No digits after the optional sign yields 0.""",
        "why": """The grammar is a prefix: spaces, at most one sign, then the longest digit run. Everything after that prefix is discarded, so a single left-to-right scan with three phases is complete. Clamping models saturating conversion into a 32-bit register: values past INT_MAX become INT_MAX, past INT_MIN become INT_MIN. Python's unlimited ints make the 'detect overflow during multiply' dance optional; the mathematical value is still clipped to that range.""",
        "walkthrough": """'  -42abc': skip two spaces, sign -, digits 4 then 2, stop at 'a', value -42, inside range. '4193 with words' reads 4193. '+-12' reads sign +, then '-' is not a digit, value 0. '  +  1' signs at '+', next is space, value 0. '91283472332' exceeds INT_MAX and clamps to 2147483647. '-91283472332' clamps to -2147483648.""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Leading spaces, then sign, then digits",
            "No digits at all, or sign without digits",
            "Digits followed by junk, which must be ignored",
            "Value exactly INT_MAX or INT_MIN",
            "Value that overflows 32-bit in either direction",
            "Leading zeros",
        ],
        "mistakes": [
            "Using strip() and then allowing inner spaces as part of the number",
            "Treating tabs or other whitespace as leading skip if the spec only allows ' '",
            "Continuing to parse after a non-digit (reading '12a3' as 123)",
            "Wrapping with modulo 2^32 instead of clamping",
            "Applying the sign to only the first digit",
        ],
        "takeaway": """atoi is a three-phase scan—spaces, optional sign, digits—then clamp to 32-bit signed range.""",
        "alternatives": """In languages with 32-bit ints, before value = value*10+digit check whether value > INT_MAX//10 or the equal-and-last-digit-too-large case, and return the clamped bound immediately. Python can accumulate then clip.""",
    },
    299: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def countPrimes(self, n: int) -> int:
        if n <= 2:
            return 0
        is_prime = [True] * n
        is_prime[0] = False
        is_prime[1] = False
        factor = 2
        while factor * factor < n:
            if is_prime[factor]:
                for multiple in range(factor * factor, n, factor):
                    is_prime[multiple] = False
            factor += 1
        return sum(is_prime)
""",
        "plain": """Count how many primes are strictly less than n. 0 and 1 are not prime. n itself is excluded even if it is prime. For n <= 2 the answer is 0.""",
        "pattern": """Sieve of Eratosthenes. Allocate a boolean table for 0..n-1, mark 0 and 1 composite, then for each remaining prime p, mark multiples p*p, p*p+p, ... as composite. Counting True entries at the end is the number of primes in [2, n).""",
        "brute": """For each candidate k from 2 to n-1, trial-divide k by every integer up to sqrt(k). That is about n * sqrt(n) work and will not pass large n.""",
        "brute_complexity": ("O(n sqrt(n))", "O(1)"),
        "optimal": """If n <= 2, return 0. Create is_prime of length n, all True except indices 0 and 1. Let factor run while factor * factor < n. When is_prime[factor] is still True, factor is prime; start crossing off at factor*factor (smaller multiples were already hit by smaller primes) with step factor. Finally return the sum of the boolean table (True counts as 1).""",
        "why": """Every composite m < n has a prime factor p <= sqrt(m) < n, so m is marked when that p is processed. Starting at p*p is safe because any smaller multiple k*p with k < p was already marked when k's smallest prime factor ran. The table length n with indices 0..n-1 naturally excludes n, matching 'strictly less than n'.""",
        "walkthrough": """n = 10. Table for 0..9. factor 2 marks 4,6,8. factor 3 marks 9 (3*3); 6 was already marked. factor 4: 16 is not < 10, loop ends. Remaining True: 2,3,5,7. Count 4. n = 2: no primes < 2, return 0. n = 3: only 2.""",
        "complexity": ("O(n log log n)", "O(n)"),
        "edges": [
            "n <= 2, answer 0",
            "n = 3, answer 1 (just 2)",
            "n itself prime, must not be counted",
            "Large n where starting the inner loop at p*p matters for speed",
        ],
        "mistakes": [
            "Sieving through n inclusive and counting n when it is prime",
            "Starting the inner loop at 2*p instead of p*p (correct but slower)",
            "Using n % k checks without a sieve",
            "Marking even numbers only and forgetting odd composites",
        ],
        "takeaway": """Primes strictly below n are a sieve of length n: mark multiples of each prime starting at p^2, then count the flags.""",
        "alternatives": """A linear sieve (smallest-prime-factor table) also runs in O(n) and generates each composite once. The classic Eratosthenes sieve is the expected interview solution. Wheel factorization and bit-packed sieves are optimization trivia.""",
    },
    300: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        heading = 0
        x = 0
        y = 0
        for command in instructions:
            if command == "L":
                heading = (heading - 1) % 4
            elif command == "R":
                heading = (heading + 1) % 4
            else:
                dx, dy = directions[heading]
                x += dx
                y += dy
        return (x == 0 and y == 0) or heading != 0
""",
        "plain": """A robot starts at the origin facing north and repeats a string of G (advance), L (turn left 90°), and R (turn right 90°) forever. Decide whether its path stays inside some circle of finite radius. If it walks off to infinity in a straight-ish drift, the path is unbounded.""",
        "pattern": """Simulate one cycle, then use the net pose. The infinite path is bounded iff after one copy of the string the robot is back at the origin or is not facing north. A heading change of 90° or 270° closes after four cycles; 180° closes after two; a net translation while still facing north never comes back.""",
        "brute": """Run the instructions many times (for example four, or thousands) and see whether coordinates stay small. Four cycles is actually enough, but you have to argue why; simulating one cycle and applying the heading rule is the same fact without extra loops.""",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": """Encode headings as 0=N, 1=E, 2=S, 3=W with step vectors (0,1), (1,0), (0,-1), (-1,0). Walk the string once, turning with ±1 mod 4 and stepping on G. After the cycle, return True if (x, y) is (0, 0) or heading is not 0. That is the entire predicate.""",
        "why": """Repeating a rigid motion on the plane: translation T composed with rotation R. If R is a 90°/270° turn, R^4 is identity and the four translations cancel into a closed parallelogram (the robot returns to the origin facing north after four cycles). If R is 180°, two cycles suffice. If R is 0° (still north) then the motion is pure translation T; that is bounded only when T is the zero vector. Hence 'origin or not facing north' after one cycle. Facing south with a nonzero offset still bounds because the second cycle inverts the offset.""",
        "walkthrough": """'GL': G to (0,1) facing north, L to face west. Not origin, heading != north -> True (it will cycle a square). 'GG': end at (0,2) facing north -> False, it marches up the y-axis. 'GGLLGG': G,G to (0,2) north, L,L to face south, G,G back to (0,0) south. Origin -> True even though heading is south. 'GR': G to (0,1), R face east, bounded (circles).""",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty instruction string: stay at origin, bounded",
            "Only turns, no G: stay at origin",
            "Only G: unbounded unless the string is empty",
            "Net 180° turn with a leftover offset",
            "Net 0° turn that happens to return to origin (a self-cancelling out-and-back)",
        ],
        "mistakes": [
            "Requiring a return to the origin after one cycle, missing the 'turned but displaced' case",
            "Requiring the original heading, missing that a 90° turn still bounds",
            "Using a 4-cycle simulation but comparing floating positions with error",
            "Mixing up L/R so heading 1 is west instead of east; the boundedness test still often works, but walkthroughs fail",
            "Simulating forever without a termination argument",
        ],
        "takeaway": """One cycle of the robot is enough: bounded iff it is back home or no longer facing north, because a residual rotation folds the path into a loop.""",
        "alternatives": """Execute the string four times and check that the pose is origin facing north, or that the Manhattan displacement after four cycles is 0. Same O(n), slightly more work, same theorem.""",
    },
}
