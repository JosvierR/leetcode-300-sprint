"""Content for sprints 081-100."""

PROBLEMS = {
    81: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1
""",
        "plain": "You are given a strictly increasing array of integers and a target value. Return the index where the target lives, or -1 if it is not present. The array is already sorted, so you never need to scan every element.",
        "pattern": "Classic closed-interval binary search on array indices. The search space is the inclusive range [lo, hi]. The predicate at mid is a three-way comparison against the target: equal (done), too small (discard the left half including mid), or too large (discard the right half including mid). Because the array is sorted, every discarded half is guaranteed not to contain the target.",
        "brute": "Walk the array from left to right and compare each value to the target. The first match is the answer. This is correct but ignores the ordering.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Keep two inclusive bounds lo and hi that always contain the target if it exists. At each step take mid = (lo + hi) // 2. If nums[mid] equals the target, return mid. If nums[mid] is smaller, every index at or left of mid is also smaller, so set lo = mid + 1. Otherwise every index at or right of mid is larger, so set hi = mid - 1. When lo passes hi, the target is absent.",
        "why": "The invariant is: if the target exists, it lies in nums[lo..hi]. Sorting makes the predicate monotonic: all values left of mid are <= nums[mid], all values right are >= nums[mid]. Discarding the half that cannot contain the target preserves the invariant and strictly shrinks the interval, so the loop terminates.",
        "walkthrough": "nums = [-4, -1, 2, 5, 8, 13], target = 8. Start lo=0, hi=5. mid=2, nums[2]=2 < 8, so lo=3. mid=4, nums[4]=8, return 4. If the target had been 7, the next step would be hi=3, then lo=hi=3 with nums[3]=5 < 7 so lo=4, then lo>hi and the search reports -1.",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Single-element array that matches or misses",
            "Target smaller than nums[0] or larger than nums[-1]",
            "Target sits at either endpoint",
        ],
        "mistakes": [
            "Using lo < hi without adjusting the update rules, which can skip the last index",
            "Computing mid as lo + (hi - lo) / 2 with float division",
            "Forgetting to return -1 when the interval empties",
        ],
        "takeaway": "Closed-interval binary search keeps lo and hi inclusive and moves the bound that just failed, so the live window always shrinks and never skips the last candidate.",
        "alternatives": "An open-interval version uses hi = n and the loop `while lo < hi`, then checks nums[lo] after exit. Same complexity; the closed form above is the usual interview default.",
    },
    82: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        lo, hi = 0, rows * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            value = matrix[mid // cols][mid % cols]
            if value == target:
                return True
            if value < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
""",
        "plain": "A matrix is filled so that each row is sorted left to right and the first entry of a row is larger than the last entry of the previous row. That makes the whole grid one long increasing sequence. Decide whether a target appears anywhere in it.",
        "pattern": "Treat the matrix as a virtual 1D sorted array of length rows * cols. Binary search on the flattened index, then map mid back with row = mid // cols and col = mid % cols. Search space is [0, rows*cols-1]. Predicate: compare the mapped cell to the target. Monotonic because flattening a row-wise sorted matrix with row starts above the previous row's end yields a globally sorted sequence.",
        "brute": "Scan every cell. Correct, but you pay for every entry even though the layout is fully ordered.",
        "brute_complexity": ("O(m*n)", "O(1)"),
        "optimal": "Binary search over the flattened range. Convert the midpoint index into coordinates, read that cell, and shrink the 1D interval exactly as in ordinary binary search. No extra array is allocated; the mapping is O(1).",
        "why": "Because each row continues after the previous row, index i in the virtual array is strictly increasing in i. The same discard argument as 1D binary search applies: everything left of a too-small cell is smaller, everything right of a too-large cell is larger.",
        "walkthrough": "matrix = [[2, 4, 6], [8, 10, 12], [14, 16, 18]], target = 10, so 9 virtual slots. lo=0, hi=8. mid=4 maps to (1, 1) = 10, hit. For target = 7 the same mid=4 is too big, hi=3; mid=1 maps to (0, 1)=4 which is too small, lo=2; mid=2 maps to (0, 2)=6 too small, lo=3; mid=3 maps to (1, 0)=8 too big, hi=2; lo>hi, absent.",
        "complexity": ("O(log(m*n))", "O(1)"),
        "edges": [
            "1x1 matrix",
            "Target smaller than matrix[0][0] or larger than the bottom-right cell",
            "Target equal to the last element of a row (the wrap into the next row is the interesting mapping)",
        ],
        "mistakes": [
            "Using mid % rows instead of mid % cols when recovering the column",
            "Binary searching each row separately (works but slower: O(m log n))",
            "Assuming the matrix is sorted by columns instead of as a concatenated sequence",
        ],
        "takeaway": "When a 2D layout is globally sorted in row-major order, binary search the flattened index and map back with division and remainder.",
        "alternatives": "You can binary search the first column to pick a row, then binary search that row. Same idea, two searches instead of one virtual array.",
    },
    83: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_needed(speed: int) -> int:
            total = 0
            for pile in piles:
                total += (pile + speed - 1) // speed
            return total

        lo, hi = 1, max(piles)
        while lo < hi:
            mid = (lo + hi) // 2
            if hours_needed(mid) <= h:
                hi = mid
            else:
                lo = mid + 1
        return lo
""",
        "plain": "There are several piles of bananas and a fixed number of hours. In one hour you may eat from only one pile, at a chosen integer speed of k bananas per hour (a leftover pile still costs a full hour). Find the smallest k that finishes every pile within the hour budget.",
        "pattern": "Binary search on the answer. Search space is eating speed in [1, max(piles)] — anything faster than the largest pile cannot help. Predicate: hours_needed(k) = sum(ceil(pile / k)) <= h. This predicate is monotonic: raising k never increases hours, so the feasible speeds form a suffix of the range. Find the leftmost feasible k.",
        "brute": "Try every speed from 1 up to the largest pile, compute hours each time, and return the first speed that fits. Correct but linear in the value range.",
        "brute_complexity": ("O(n * max(piles))", "O(1)"),
        "optimal": "Binary search speed. For a candidate mid, add ceil(pile / mid) across piles using integer arithmetic (pile + mid - 1) // mid. If that total is at most h, mid is feasible and you can try slower (hi = mid). Otherwise mid is too slow (lo = mid + 1). Return lo when the window collapses.",
        "why": "Hours as a function of speed is nonincreasing. Once a speed works, every larger speed also works. Binary search therefore finds the boundary between 'too slow' and 'fast enough' in logarithmic probes, and each probe is a linear scan of the piles.",
        "walkthrough": "piles = [4, 11, 20], h = 6. Speeds 1..20. mid=10 needs ceil(4/10)+ceil(11/10)+ceil(20/10) = 1+2+2 = 5 <= 6, so hi=10. mid=5 needs 1+3+4 = 8 > 6, so lo=6. mid=8 needs 1+2+3 = 6, hi=8. mid=7 needs 1+2+3 = 6, hi=7. mid=6 needs 1+2+4 = 7 > 6, lo=7. Answer 7.",
        "complexity": ("O(n log M) where M = max(piles)", "O(1)"),
        "edges": [
            "h equals the number of piles, so you must eat at max(piles) (one pile per hour)",
            "A single pile",
            "h far larger than n, so a small speed still works",
        ],
        "mistakes": [
            "Using float division and math.ceil in a way that overflows or drifts",
            "Setting the high bound to sum(piles) instead of max(piles) (harmless but slower)",
            "Returning mid from an infeasible probe instead of shrinking toward the first feasible speed",
        ],
        "takeaway": "When cost decreases as the candidate answer grows, binary search the numeric range and test feasibility with a linear scan.",
    },
    84: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]
""",
        "plain": "A strictly increasing array was rotated at an unknown pivot, so it looks like two increasing runs glued together. There are no duplicates. Return the smallest value — the original start of the unrotated array.",
        "pattern": "Binary search for the rotation boundary. Search space is indices [lo, hi]. Predicate: nums[mid] > nums[hi] means the minimum still sits to the right of mid (the left run is the larger, unrotated tail). Otherwise the right side including mid is nondecreasing toward hi, so the minimum is at mid or left of it. The predicate 'minimum is in the right half' is monotonic along a rotated unique array because there is a single drop.",
        "brute": "Scan once and track the minimum. Linear, and you ignore that only one descent exists.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Compare nums[mid] with nums[hi], not with nums[lo]. If mid is in the left (larger) run, nums[mid] > nums[hi] and you drop indices up through mid. If mid is in the right (smaller) run, nums[mid] <= nums[hi] and you drop everything after mid. Stop when lo == hi; that index holds the unique minimum.",
        "why": "In a rotated unique sorted array there is exactly one place where a value exceeds the next. Everything after that drop is the original prefix, which starts at the global min. Comparing against the right endpoint tells you which side of mid the drop is on, so one half can be discarded.",
        "walkthrough": "nums = [6, 8, 9, 1, 3, 4]. lo=0, hi=5. mid=2, nums[2]=9 > nums[5]=4, so the min is right of 9: lo=3. mid=4, nums[4]=3 <= 4, so hi=4. mid=3, nums[3]=1 <= 3, hi=3. lo==hi, return 1. If the array was never rotated, nums[mid] is never greater than nums[hi], so hi keeps sliding to 0 and you return nums[0].",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "No rotation (already sorted)",
            "Rotation by one (minimum at the end or at index 1)",
            "Two-element array",
        ],
        "mistakes": [
            "Comparing nums[mid] with nums[lo] when the array is not rotated — the left half looks sorted and you can discard the minimum",
            "Using lo <= hi and returning nums[mid] without a clear exit, which loops or skips",
            "Assuming duplicates are allowed; that variant needs a different shrink (see sprint 090)",
        ],
        "takeaway": "On a rotated unique array, compare mid with the right endpoint to learn which half still contains the single descent — that descent is the minimum.",
    },
    85: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1
""",
        "plain": "Search for a target in an array that was sorted in increasing order and then rotated. Values are unique. Return the index, or -1 if the target is missing.",
        "pattern": "At every mid, exactly one of the two halves [lo, mid] or [mid, hi] is contiguous and sorted. Identify that sorted half by comparing nums[lo] and nums[mid]. Then ask whether the target lies inside that sorted range; if yes, discard the other half, otherwise discard the sorted half. Search space is indices. The 'which half is sorted' test plus a range check restores a monotonic discard.",
        "brute": "Linear scan. Fine for tiny inputs, not for the log-time requirement.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Closed-interval search. After the equality check, if nums[lo] <= nums[mid] the left half is sorted. Target belongs there when it is between nums[lo] and nums[mid] (left inclusive, mid exclusive because mid already missed). Otherwise search the right. The symmetric argument applies when the right half is the sorted one. Empty interval means not found.",
        "why": "Rotation splits the array into two increasing runs. A midpoint always sits in one run, so one side of mid has no wrap. Once you know a wrap-free interval, ordinary range membership tells you whether to keep it. Uniqueness makes nums[lo] <= nums[mid] a reliable 'left is sorted' test.",
        "walkthrough": "nums = [7, 8, 1, 3, 5], target = 3. lo=0, hi=4, mid=2, nums[2]=1. nums[0]=7 > 1, so the right half [1, 3, 5] is sorted. Target 3 sits in (1, 5], so lo=3. Next mid=3, nums[3]=3, return 3. For target = 8: same first mid, 8 is not in (1, 5], so hi=1. Now the window is [7, 8]. mid=0, left half is sorted, but 8 is not in [7, 7), so lo=1. nums[1]=8, return 1.",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Array not rotated",
            "Target is the rotation pivot (the minimum)",
            "Two elements",
        ],
        "mistakes": [
            "Forgetting the equality nums[lo] == nums[mid] still means the left half is sorted when values are unique",
            "Using <= on both ends of the target range and double-counting mid",
            "Treating the problem like an unrotated search and comparing only to nums[mid]",
        ],
        "takeaway": "In a rotated unique array, always identify the sorted half first, then decide whether the target belongs in that half.",
        "alternatives": "Find the minimum index with sprint 084's method, then binary search the appropriate run. Two log passes instead of one.",
    },
    86: {
        "imports": "from typing import Dict, List, Tuple",
        "helpers": "",
        "code": """class TimeMap:
    def __init__(self) -> None:
        self.store: Dict[str, List[Tuple[int, str]]] = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        self.store[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        entries = self.store[key]
        lo, hi = 0, len(entries) - 1
        answer = ""
        while lo <= hi:
            mid = (lo + hi) // 2
            stamped, value = entries[mid]
            if stamped <= timestamp:
                answer = value
                lo = mid + 1
            else:
                hi = mid - 1
        return answer
""",
        "plain": "Build a key-value map where each write also stores a timestamp. Reads ask for a key at a time t and should return the value from the latest write to that key whose timestamp is at most t, or an empty string if no such write exists. Timestamps on writes for a given key arrive in increasing order.",
        "pattern": "Per-key append-only lists of (timestamp, value). set is O(1) append. get binary searches that list for the rightmost timestamp <= t. Search space: indices of that key's history. Predicate: entries[mid].timestamp <= t. Monotonic because timestamps are strictly increasing, so the feasible prefix is contiguous and we want its last entry.",
        "brute": "On get, scan the key's list from the end (or the start) until you find a timestamp <= t. Correct, linear in the number of writes to that key.",
        "brute_complexity": ("O(1) set / O(n) get", "O(n)"),
        "optimal": "Keep a dictionary from key to a list of pairs. set appends. get runs a closed binary search that, whenever mid is still early enough, records that value and looks further right for a later admissible timestamp. If every stamp is after t, the recorded answer stays empty.",
        "why": "Writes for one key are chronological, so the list is sorted by timestamp without an extra sort. The predicate 'stamp <= t' is true for a prefix and false after, so binary search finds the boundary in log time.",
        "walkthrough": "set('load', 'v1', 2), set('load', 'v2', 5), set('load', 'v3', 9). get('load', 5): list stamps [2, 5, 9]. mid=1 stamp 5 <= 5, record v2, lo=2. mid=2 stamp 9 > 5, hi=1. Done, v2. get('load', 1) never records, returns ''. get('load', 20) keeps moving right and finishes on v3.",
        "complexity": ("O(1) set / O(log n) get", "O(n)"),
        "edges": [
            "get for a key that was never set",
            "get at a time earlier than the first write",
            "Multiple keys whose timestamp sequences are independent",
        ],
        "mistakes": [
            "Sorting on every get even though timestamps already increase",
            "Returning the first stamp <= t instead of the latest",
            "Storing one value per key and overwriting history",
        ],
        "takeaway": "When events arrive in time order, store them in a list and binary search for the latest event at or before the query time.",
        "alternatives": "bisect_right on a parallel timestamps array. Same search, slightly less code if you keep values in a second list.",
    },
    87: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        def left_value(arr: List[int], taken: int) -> float:
            if taken <= 0:
                return float("-inf")
            return float(arr[taken - 1])

        def right_value(arr: List[int], taken: int) -> float:
            if taken >= len(arr):
                return float("inf")
            return float(arr[taken])

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        left_count = (len(nums1) + len(nums2) + 1) // 2
        lo, hi = 0, len(nums1)
        while lo <= hi:
            cut1 = (lo + hi) // 2
            cut2 = left_count - cut1
            a_left = left_value(nums1, cut1)
            a_right = right_value(nums1, cut1)
            b_left = left_value(nums2, cut2)
            b_right = right_value(nums2, cut2)
            if a_left <= b_right and b_left <= a_right:
                if (len(nums1) + len(nums2)) % 2 == 1:
                    return max(a_left, b_left)
                return (max(a_left, b_left) + min(a_right, b_right)) / 2.0
            if a_left > b_right:
                hi = cut1 - 1
            else:
                lo = cut1 + 1
        return 0.0
""",
        "plain": "Given two already-sorted arrays, return the median of the sequence you would get by merging them. The merged length may be odd or even. The arrays can be different lengths, and one of them may be empty, but together they contain at least one number. The required time bound is logarithmic in the combined length, so you cannot afford a full merge.",
        "pattern": "Binary search a partition of the smaller array. Search space is how many elements cut1 from nums1 go to the left half of the virtual merge; cut2 = left_count - cut1 comes from nums2, with left_count = (m+n+1)//2 so the left half is never smaller than the right. Predicate: the partition is valid when max(left) <= min(right), i.e. nums1[cut1-1] <= nums2[cut2] and nums2[cut2-1] <= nums1[cut1], using +/- inf for empty sides. If nums1's left is too large, cut1 must shrink; if nums1's right is too small, cut1 must grow. That comparison is monotonic in cut1 because both arrays are sorted. Always search on the shorter array so cut2 stays inside the longer one.",
        "brute": "Merge the two arrays with two pointers into a new list of size m+n, then pick the middle one or two values. Simple, linear, extra memory.",
        "brute_complexity": ("O(m+n)", "O(m+n)"),
        "optimal": "Force nums1 to be the shorter array. Binary search cut1 from 0 through m. Derive cut2 so the left side always has left_count elements. Read the four border values with sentinels for the edges of each array. A valid cut yields the median immediately: the larger of the two left borders if m+n is odd, otherwise the average of that value and the smaller of the two right borders. An invalid cut moves hi left when a_left > b_right (took too many from nums1) and lo right otherwise.",
        "why": "The median only cares about the two (or one) middle positions of the merged order statistics. Any split that puts the same number of elements on the left as a true merge would, and keeps every left element <= every right element, has identified those middle values without merging. Sortedness means that if you took too many from nums1, every larger cut1 is also too large, so binary search is valid. Searching the shorter array guarantees cut2 is in [0, n]: left_count is at most n (because m <= n implies (m+n+1)//2 <= n) and at least left_count - m >= 0.",
        "walkthrough": "nums1 = [0, 2, 9], nums2 = [1, 4, 8, 12]. Combined length 7 is odd, so left_count=4. Try cut1=1, cut2=3: left borders 0 and 8, right borders 2 and 12. 8 > 2, so nums1 contributed too few: lo=2. Try cut1=2, cut2=2: left borders 2 and 4, right borders 9 and 8. Both 2 <= 8 and 4 <= 9, so the cut is valid. Odd length => median is max(2, 4) = 4, the 4th value of [0,1,2,4,8,9,12]. Empty nums1 with nums2 = [5, 6]: cut1=0, cut2=1, odd median is 5.",
        "complexity": ("O(log(min(m, n)))", "O(1)"),
        "edges": [
            "One array empty; the median is taken entirely from the other",
            "All of nums1 belongs on the left (cut1 = m) or none of it (cut1 = 0)",
            "Even combined length requiring an average of two borders",
            "Duplicate values sitting on both sides of the cut",
        ],
        "mistakes": [
            "Binary searching the longer array, which can make cut2 negative or past n",
            "Using left_count = (m+n)//2 without the +1, so an odd-length median lands on the right half",
            "Forgetting sentinels and indexing nums1[-1] or nums1[m] at the edges",
            "Moving lo/hi in the wrong direction when a_left > b_right",
        ],
        "takeaway": "Median of two sorted arrays is a partition search on the shorter array: keep left_count elements on the left and nudge the cut until both inner borders are ordered.",
        "alternatives": "A k-th-element recursive shrink (discard half of one array per step) also hits O(log(m+n)). The partition formulation above is the usual interview version.",
    },
    88: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] >= target:
                hi = mid
            else:
                lo = mid + 1
        return lo
""",
        "plain": "The array is sorted and unique. Return the index of the target if it is present; otherwise return the index where it would be inserted to keep the array sorted. That is exactly the lower bound of the target.",
        "pattern": "Lower-bound binary search. Search space is insertion indices [0, n] (n means append). Predicate: nums[mid] >= target, i.e. mid is a valid insertion point. That predicate is false for a prefix and true after, so it is monotonic. The first true index is the answer whether or not the target already exists.",
        "brute": "Scan until you see a value >= target and return that index, or n if you fall off the end.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Use a half-open interval [lo, hi) with hi starting at n. When nums[mid] is already at least the target, the insertion point is at mid or left, so hi = mid. Otherwise lo = mid + 1. On exit lo == hi is the lower bound.",
        "why": "Every index whose value is < target is an invalid insertion slot (inserting there would put the target after a larger-or-equal later hole, or equivalently those slots must stay to the left of the target). The remaining indices are all valid, and the leftmost one is the unique place an in-order insert belongs.",
        "walkthrough": "nums = [2, 4, 7, 9], target = 7. lo=0, hi=4. mid=2, nums[2]=7 >= 7, hi=2. mid=1, nums[1]=4 < 7, lo=2. lo==hi==2, found. For target = 5: same first step hi=2, then mid=1, 4 < 5, lo=2. Index 2 is where 5 would sit between 4 and 7. For target = 10, every mid is too small and lo walks to 4.",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Empty array (return 0)",
            "Target smaller than every element (return 0)",
            "Target larger than every element (return n)",
        ],
        "mistakes": [
            "Using hi = n - 1 and then being unable to return n for a target past the end",
            "Returning mid on equality instead of continuing left — here equality is already the insert index, so either policy works if you stop, but mixing it with a closed interval is a common off-by-one",
            "Assuming the target always exists",
        ],
        "takeaway": "Search-insert is lower bound: binary search the first index whose value is >= target, allowing the answer to be n.",
    },
    89: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo
""",
        "plain": "An array of distinct neighbors (nums[i] != nums[i+1]) is given. A peak is an index strictly greater than its immediate neighbors; positions outside the array act as negative infinity. Return any peak index.",
        "pattern": "Binary search on slope, not on value. Search space is indices [0, n-1]. Predicate: nums[mid] < nums[mid+1] means we are on a rising edge, so a peak exists to the right (at least the run continues up, and the implicit -inf on the far right eventually falls). Otherwise we are on a falling edge or at a peak, so a peak exists at mid or to the left. Neighbor uniqueness makes the slope never flat, so the predicate is a clean binary choice and the window still contains a peak.",
        "brute": "Check each index against its neighbors, treating the ends as bordered by -inf. Return the first peak. Linear.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "While the window has at least two indices, look at the step from mid to mid+1. Climb uphill (lo = mid + 1) or walk downhill / stand on a peak (hi = mid). When lo == hi you have isolated a peak.",
        "why": "The imaginary -inf sentinels guarantee at least one peak. From any index, following an ascent cannot continue forever, so it ends at a peak; following a descent, the current index or something to its left is a peak. Each comparison therefore preserves 'this interval still contains a peak' and halves the interval.",
        "walkthrough": "nums = [3, 1, 4, 2, 6, 5]. lo=0, hi=5. mid=2, nums[2]=4 > nums[3]=2, downhill, hi=2. mid=1, nums[1]=1 < nums[2]=4, uphill, lo=2. lo==hi==2, index 2 is a peak (4 > 1 and 4 > 2). The algorithm could also have gone right on another array: [1, 3, 5, 4] climbs until index 2.",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Single element (it is a peak)",
            "Strictly increasing array (peak is the last index)",
            "Strictly decreasing array (peak is index 0)",
            "Multiple peaks; any one is acceptable",
        ],
        "mistakes": [
            "Comparing nums[mid] with nums[mid-1] without guarding mid == 0",
            "Requiring a global maximum; the problem only needs a local peak",
            "Using lo <= hi and then accessing mid+1 when mid == hi",
        ],
        "takeaway": "When you only need a local maximum and neighbors are unequal, binary search the slope: move uphill, shrink downhill.",
    },
    90: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return True
            if nums[lo] == nums[mid] == nums[hi]:
                lo += 1
                hi -= 1
            elif nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return False
""",
        "plain": "Same rotated-array search as sprint 085, except duplicates are allowed and you only need a boolean. Duplicates can make nums[lo], nums[mid], and nums[hi] equal, which hides which half is sorted.",
        "pattern": "Start from the unique-value rotated search. Search space is still indices. When you cannot tell which half is sorted — specifically nums[lo] == nums[mid] == nums[hi] — shrink both ends by one and continue. Otherwise the same 'identify the sorted half, then test the target range' predicate applies. The triple-equal case is not monotonic in a useful way, so you pay linear time in the worst case; every other step still halves.",
        "brute": "Linear scan for the target. Worst case matches the duplicate-heavy binary search, with simpler code.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Closed-interval loop. After checking mid, if the three corners are equal, drop lo and hi because those two values cannot be the only remaining copies you need (mid already missed, and they equal mid). Else if the left half is nondecreasing, search inside it when the target fits, otherwise go right. Symmetric for a sorted right half.",
        "why": "Uniqueness was what made nums[lo] <= nums[mid] mean 'no wrap on the left'. With copies, the dangerous picture is a run of the same value wrapping around both ends, so both halves look 'sorted'. Eating one duplicate from each end restores a situation where the comparison is again meaningful, at the cost of only constant progress.",
        "walkthrough": "nums = [2, 2, 2, 3, 4, 2], target = 3. lo=0, hi=5, mid=2, nums[2]=2, corners 2,2,2, shrink to lo=1, hi=4. mid=2, nums[2]=2, nums[1]=2, nums[4]=4, left half sorted. 2 <= 3 < 2 is false, lo=3. mid=3, nums[3]=3, hit. For target = 5 the same shrink happens, then the sorted-half checks never contain 5 and the interval empties.",
        "complexity": ("O(n) worst case, O(log n) when duplicates are sparse", "O(1)"),
        "edges": [
            "All values identical and the target is that value or not",
            "Duplicates only on one side, so the triple-equal shrink never fires",
            "Array of length 1",
        ],
        "mistakes": [
            "Using the unique-value code unchanged; [1,0,1,1,1] fools the 'left is sorted' test",
            "Shrinking only lo, which can leave a symmetric duplicate on hi and still confuse the next test",
            "Returning the index instead of a boolean",
        ],
        "takeaway": "Rotated search with duplicates is the unique-value algorithm plus an escape hatch: when lo, mid, and hi are equal, shrink the ends.",
    },
    91: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def lower_bound(value: int) -> int:
            lo, hi = 0, len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] >= value:
                    hi = mid
                else:
                    lo = mid + 1
            return lo

        left = lower_bound(target)
        if left == len(nums) or nums[left] != target:
            return [-1, -1]
        right = lower_bound(target + 1) - 1
        return [left, right]
""",
        "plain": "In a sorted array that may contain duplicates, return the first and last indices of a target, or [-1, -1] if it never appears.",
        "pattern": "Two lower-bound searches. Search space is [0, n]. First predicate: nums[mid] >= target, giving the leftmost occurrence (or the insertion point). Second predicate: nums[mid] >= target + 1, giving the first index after the run; subtract one for the rightmost occurrence. Both predicates are monotonic because the array is sorted. If the first bound is out of range or not the target, the run is empty.",
        "brute": "One left-to-right pass recording the first and last matching index. Linear.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "Binary search the lower bound of target. Reject immediately if that index is not a hit. Binary search the lower bound of target+1 and step back one index for the right edge. Integer targets make target+1 safe; you do not need a separate 'upper bound' comparator if you reuse lower_bound this way.",
        "why": "A contiguous run of equals in a sorted array is a segment. Lower bound finds the left endpoint of {x | x >= target}. The left endpoint of {x | x >= target+1} is one past the run. Two logarithmic probes locate both ends without scanning the run, which can be length n.",
        "walkthrough": "nums = [1, 2, 2, 2, 4, 6], target = 2. lower_bound(2): mid probes drive lo to 1, nums[1]=2. lower_bound(3): lo lands on 4 (value 4). Right edge 3. Result [1, 3]. For target = 5, lower_bound(5) is index 5 (value 6) which is not 5, so [-1, -1].",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Empty array",
            "Target appears once",
            "Entire array equals the target",
            "Target smaller than nums[0] or larger than nums[-1]",
        ],
        "mistakes": [
            "One binary search that stops at any hit, then expands linearly — that becomes O(n) on a full-array run",
            "Off-by-one on the upper bound (returning the first index that is already > target without subtracting)",
            "Using a closed interval for lower bound and returning hi vs lo inconsistently",
        ],
        "takeaway": "First and last positions are two bound searches: leftmost >= target and one before leftmost >= target+1.",
        "alternatives": "A dedicated upper-bound search with predicate nums[mid] > target is equivalent to lower_bound(target+1).",
    },
    92: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def can_ship(capacity: int) -> bool:
            used_days = 1
            load = 0
            for weight in weights:
                if load + weight > capacity:
                    used_days += 1
                    load = 0
                load += weight
            return used_days <= days

        lo, hi = max(weights), sum(weights)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_ship(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
""",
        "plain": "Packages must be shipped in order, split into at most `days` contiguous batches. The ship's capacity is the maximum total weight of any batch. Find the smallest capacity that still finishes on time.",
        "pattern": "Binary search on the answer (capacity). Search space is [max(weights), sum(weights)]: a ship must lift the heaviest package, and summing everything into one day is always enough. Predicate: a greedy left-to-right packing uses at most `days` batches when no batch exceeds the candidate capacity. Larger capacity never needs more days, so the predicate is monotonic; take the leftmost true capacity.",
        "brute": "Try every capacity from max(weights) to sum(weights) and return the first that packs in time. Linear in the value range.",
        "brute_complexity": ("O(n * sum(weights))", "O(1)"),
        "optimal": "Binary search capacity. The feasibility check walks the array once, starting a new day whenever the next package would overflow the current load. If mid works, try smaller; else mid is too tight. Return the final lo.",
        "why": "Packing is forced to be in order, so the greedy 'fill the current day until the next item does not fit' is optimal for a fixed capacity: delaying a split cannot reduce the number of days. Feasibility is therefore a clean yes/no, and it turns true and stays true as capacity grows.",
        "walkthrough": "weights = [3, 2, 6, 4], days = 3. lo=6, hi=15. mid=10: batches (3+2), (6+4) = 2 days, feasible, hi=10. mid=8: (3+2), (6), (4) = 3 days, feasible, hi=8. mid=7: (3+2), (6), (4) still 3, hi=7. mid=6: (3+2), (6), (4) = 3, hi=6. Answer 6. Capacity 5 is illegal because 6 itself does not fit, which is why lo starts at max(weights).",
        "complexity": ("O(n log S) where S = sum(weights)", "O(1)"),
        "edges": [
            "days == 1, answer is the total sum",
            "days == n, answer is max(weights)",
            "A single very heavy package among small ones",
        ],
        "mistakes": [
            "Reordering packages; order is fixed",
            "Starting lo at 0 or 1 even when a package exceeds that capacity",
            "Counting a new day after the last package (off-by-one on used_days)",
        ],
        "takeaway": "Ordered batching with a capacity limit is binary search on capacity plus a greedy 'start a new batch when the next item overflows'.",
    },
    93: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def can_split(limit: int) -> bool:
            pieces = 1
            running = 0
            for value in nums:
                if running + value > limit:
                    pieces += 1
                    running = 0
                running += value
            return pieces <= k

        lo, hi = max(nums), sum(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_split(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
""",
        "plain": "Split an array into exactly k nonempty contiguous subarrays. Minimize the maximum subarray sum among those pieces. Same numeric shape as shipping packages: the 'capacity' is the allowed largest sum, and the 'days' are the allowed number of pieces.",
        "pattern": "Binary search on the minimized maximum. Search space [max(nums), sum(nums)]. Predicate: the array can be covered with at most k contiguous pieces each summing to <= mid (using extra pieces only when needed is fine because leftover budget can always split further, and we only care that k is sufficient). Monotonic: a larger limit never requires more pieces. This is the same binary-search-on-answer as sprint 092.",
        "brute": "Recursively try every split position for k-1 cuts and track the best max-sum. Exponential, or O(n^2 k) with DP on prefix sums.",
        "brute_complexity": ("O(n^2 * k)", "O(n*k)"),
        "optimal": "Identical loop to shipWithinDays: low bound is the heaviest element (a piece cannot be smaller than its largest value), high bound is the whole sum (k=1). Feasibility greedily starts a new piece when adding the next value would exceed mid. The smallest feasible mid is the minimized maximum.",
        "why": "For a fixed limit, the fewest contiguous pieces you need is produced by packing each piece as full as possible. If that count is <= k you can always split further to use exactly k pieces without increasing the max, so 'at most k' is the right predicate. The DP alternative computes the same answer more slowly.",
        "walkthrough": "nums = [5, 1, 4, 2, 3], k = 3. lo=5, hi=15. mid=10: pieces (5+1+4), (2+3) = 2 <= 3, hi=10. mid=7: (5+1), (4+2), (3) = 3, hi=7. mid=6: (5+1), (4), (2+3) = 3, hi=6. mid=5: (5), (1+4), (2+3) = 3, hi=5. Answer 5. Each piece sum is at most 5 (5 | 1+4 | 2+3).",
        "complexity": ("O(n log S) where S = sum(nums)", "O(1)"),
        "edges": [
            "k == 1 (answer is the total sum)",
            "k == n (answer is max(nums))",
            "Zeros mixed with positive numbers",
        ],
        "mistakes": [
            "Allowing non-contiguous groups",
            "Using a predicate of exactly k pieces in the greedy pack — the greedy counts the minimum pieces, so compare with <= k",
            "Forgetting that a single nums[i] > mid is immediately infeasible (handled by lo = max(nums))",
        ],
        "takeaway": "Minimizing the largest contiguous-group sum is the shipping-capacity problem: binary search the limit, greedy-split to count pieces.",
        "alternatives": "DP: dp[i][p] = min max-sum to split the first i elements into p parts. O(n^2 k) time, useful when k is tiny and you want an explicit reconstruction.",
    },
    94: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        n = len(bloomDay)
        if m > n // k:
            return -1

        def can_make(day: int) -> bool:
            bouquets = 0
            adjacent = 0
            for bloom in bloomDay:
                if bloom <= day:
                    adjacent += 1
                    if adjacent == k:
                        bouquets += 1
                        adjacent = 0
                else:
                    adjacent = 0
            return bouquets >= m

        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_make(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
""",
        "plain": "Each flower blooms on a given day and then stays bloomed. A bouquet needs k adjacent flowers. You need m bouquets. Return the earliest day this is possible, or -1 if there are not enough flowers in the garden.",
        "pattern": "Binary search on the day. Search space is [min(bloomDay), max(bloomDay)]. Predicate: after waiting `day`, greedy-scan the row, grouping runs of bloomed flowers into as many non-overlapping k-blocks as possible, and check that the count is at least m. Waiting longer only adds bloomed flowers, never removes them, so the predicate is monotonic. If m*k > n there is no solution.",
        "brute": "For each distinct bloom day (or every day from 1 to max), simulate which flowers are open and count adjacent groups. Heavy if the day range is large.",
        "brute_complexity": ("O(n * D) where D is the day range", "O(1)"),
        "optimal": "Reject when m > n // k (integer form of m*k > n, avoiding a huge product only for readability). Binary search the day. The scan resets the adjacent counter on any unbloomed flower so bouquets cannot skip a gap. Non-overlapping groups are optimal because overlapping would only waste flowers.",
        "why": "Once a flower has bloomed it remains available, so the set of usable positions grows with the day. More usable positions can only increase (or hold) the number of disjoint k-runs, never decrease it. The first day the greedy count hits m is therefore the global earliest.",
        "walkthrough": "bloomDay = [4, 1, 4, 2, 5], m = 2, k = 2. Need 4 flowers, have 5. lo=1, hi=5. mid=3: open pattern [no, yes, no, yes, no] — no adjacent pair, infeasible, lo=4. mid=4: [yes, yes, yes, yes, no] yields two pairs and a leftover, feasible, hi=4. Answer 4. Day 2 only opens indices 1 and 3, which are not adjacent.",
        "complexity": ("O(n log D) where D = max(bloomDay) - min(bloomDay)", "O(1)"),
        "edges": [
            "m * k > n, return -1 immediately",
            "k == 1 (every bloomed flower is a bouquet)",
            "All flowers bloom on the same day",
        ],
        "mistakes": [
            "Allowing non-adjacent flowers in one bouquet",
            "Reusing a flower across two bouquets (must reset the adjacent counter after each bouquet)",
            "Binary searching days from 1 without proving the garden can ever supply m*k flowers",
        ],
        "takeaway": "Earliest day to finish adjacent-group tasks is binary search on time plus a linear scan that packs k-length bloomed runs.",
    },
    95: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def successfulPairs(
        self, spells: List[int], potions: List[int], success: int
    ) -> List[int]:
        potions.sort()
        potion_count = len(potions)
        pairs = []
        for spell in spells:
            lo, hi = 0, potion_count
            while lo < hi:
                mid = (lo + hi) // 2
                if spell * potions[mid] >= success:
                    hi = mid
                else:
                    lo = mid + 1
            pairs.append(potion_count - lo)
        return pairs
""",
        "plain": "Each spell has an integer strength. A potion pairs successfully with a spell when spell * potion >= success. For every spell, count how many potions succeed with it.",
        "pattern": "Sort the potions once. For each spell, binary search the first potion that is strong enough: the smallest potion[j] with spell * potion[j] >= success. Search space is potion indices [0, n]. Predicate: spell * potions[mid] >= success, which becomes true and stays true after potions are sorted. The successful count is n minus that lower bound.",
        "brute": "For every spell, scan every potion and count products that meet the threshold. O(len(spells) * len(potions)).",
        "brute_complexity": ("O(n*m)", "O(1)"),
        "optimal": "Sort potions ascending. For each spell run a lower-bound search on the product predicate. Everything from that index to the end succeeds. Do not precompute ceil(success / spell) in integers without care — comparing the product directly avoids overflow-prone ceiling math in languages with fixed ints; in Python either is fine, and the product test is clearer.",
        "why": "After sorting, success vs a fixed spell is a suffix of the potion array. One bound search finds the start of that suffix. Sorting is paid once; each spell then costs a log factor.",
        "walkthrough": "spells = [3, 10, 4], potions = [2, 8, 5, 1], success = 20. Sorted potions [1, 2, 5, 8]. Spell 3: 3*1=3, 3*2=6, 3*5=15, 3*8=24 — lower bound index 3, count 1. Spell 10: 10*1=10 < 20, 10*2=20 >= 20, index 1, count 3. Spell 4: 4*5=20, index 2, count 2. Result [1, 3, 2].",
        "complexity": ("O((n + m) log n) where n = len(potions), m = len(spells)", "O(n)"),
        "edges": [
            "No potion works for a spell (count 0)",
            "Every potion works (count n)",
            "success = 1 so almost everything pairs",
            "Very large spell and potion values; use the product compare as written",
        ],
        "mistakes": [
            "Sorting spells instead of potions, then losing the original spell order in the answer",
            "Using a strict > success when the requirement is >=",
            "Computing the bound with integer division that floors when you needed a ceiling",
        ],
        "takeaway": "Sort one side of a product threshold, then lower-bound the first partner that makes the product large enough.",
    },
    96: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            missing = arr[mid] - mid - 1
            if missing >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo + k
""",
        "plain": "You are given a strictly increasing sequence of positive integers, possibly with gaps. Return the k-th positive integer that does not appear in the sequence.",
        "pattern": "Binary search on the index. Search space is [0, n]. At index mid, the count of missing positives before arr[mid] is arr[mid] - (mid + 1). Predicate: missing(mid) >= k means the k-th missing is at or before this index (or before the end if we go to n). The missing count is nondecreasing in mid, so the predicate is monotonic. The first index where missing >= k is lo; the k-th missing value is lo + k.",
        "brute": "Walk from 1 upward, skipping numbers that appear in arr (or walk arr and subtract how many integers you have consumed). Stop at the k-th miss. Linear in arr[-1] or in n+k.",
        "brute_complexity": ("O(n + k)", "O(1)"),
        "optimal": "Half-open binary search for the smallest index whose missing-before count is at least k. If even arr[-1] is missing fewer than k numbers, lo becomes n. In all cases the answer is k plus the number of present values that sit before that missing number, which is exactly lo.",
        "why": "Between 1 and arr[i] there are arr[i] positives and i+1 present values, so arr[i]-i-1 numbers were skipped. That count only grows as i grows. Once you know how many array elements are still to the left of the k-th hole, you shift k by that many present numbers: hole = k + lo.",
        "walkthrough": "arr = [2, 3, 6, 10], k = 4. Missing before each: index0: 2-1=1; index1: 3-2=1; index2: 6-3=3; index3: 10-4=6. First missing >= 4 is index 3, lo=3, answer 3+4=7. The missing list is 1,4,5,7,8,9,... so the 4th is 7. If k = 1, lo=0, answer 1. If k = 8, missing at the last index is only 6, lo=4, answer 12 (8 holes after using all 4 present numbers: 1,4,5,7,8,9,11,12).",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "arr starts at 1, so the first hole is after some prefix",
            "k-th missing is smaller than arr[0] (lo stays 0, answer k)",
            "k-th missing is larger than arr[-1] (lo becomes n)",
        ],
        "mistakes": [
            "Using arr[mid] - mid without the extra -1",
            "Returning arr[lo] - 1 or similar shortcuts that fail when lo == n",
            "Binary searching the value domain 1..arr[-1]+k with a linear scan inside, which is slower than indexing missing counts",
        ],
        "takeaway": "How many positives are missing before index i is arr[i]-i-1; binary search that count, then the k-th hole is k plus the index you land on.",
    },
    97: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] < arr[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo
""",
        "plain": "The array strictly increases up to a single peak and then strictly decreases (a mountain). Return the peak's index. The peak is never the first or last element.",
        "pattern": "Same slope binary search as find-peak, with a stronger guarantee: exactly one peak. Search space [0, n-1]. Predicate arr[mid] < arr[mid+1] means you are still on the ascent, so the peak is strictly right of mid. Otherwise you are on the descent or at the peak, so the peak is at mid or left. Unimodal shape makes the predicate flip from true to false exactly once.",
        "brute": "Linear scan for the first index where arr[i] > arr[i+1], or argmax. Fine, but not the intended log solution.",
        "brute_complexity": ("O(n)", "O(1)"),
        "optimal": "While lo < hi, climb when the next element is larger, otherwise pull hi down to mid. The collapsed index is the unique summit.",
        "why": "A mountain has one ascent and one descent. The comparison arr[mid] vs arr[mid+1] tells you which side of the summit you are on. You never need sentinels because the problem promises the peak is interior, so mid+1 is in range while lo < hi.",
        "walkthrough": "arr = [1, 3, 7, 8, 4, 2]. lo=0, hi=5. mid=2, 7 < 8, lo=3. mid=4, 4 > 2, hi=4. mid=3, 8 > 4, hi=3. Return 3. For a short mountain [0, 5, 1], first mid=1, 5 > 1, hi=1, already the peak.",
        "complexity": ("O(log n)", "O(1)"),
        "edges": [
            "Peak just after the first element [1, 4, 3, 2]",
            "Peak just before the last element [1, 2, 3, 0]",
            "Length 3, the minimum mountain",
        ],
        "mistakes": [
            "Searching for a value instead of a slope",
            "Using lo <= hi and then reading arr[mid+1] when mid is the last index",
            "Returning arr[lo] instead of the index",
        ],
        "takeaway": "A mountain array is unimodal: binary search the unique place the slope changes from up to down.",
        "alternatives": "Ternary search on a unimodal array also works; binary search on adjacent slope is simpler and has tighter constants.",
    },
    98: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        lo, hi = 0, len(arr) - k
        while lo < hi:
            mid = (lo + hi) // 2
            if x - arr[mid] > arr[mid + k] - x:
                lo = mid + 1
            else:
                hi = mid
        return arr[lo : lo + k]
""",
        "plain": "The array is sorted. Return the k closest values to x, in ascending order. If two values are equally far from x, the smaller one wins. The answer is always a contiguous window of the sorted array.",
        "pattern": "Binary search the window's starting index. Search space is starts in [0, n-k]. Predicate: the window beginning at mid is already too far left, i.e. arr[mid] is farther from x than arr[mid+k] (the element just after the window). Then any start <= mid is worse, so lo = mid + 1. Otherwise the start is at mid or left. Ties keep the left window because the problem prefers smaller values. Distance comparison is monotonic in the start index for a fixed window length on a sorted array.",
        "brute": "For every index compute (abs(arr[i]-x), arr[i]), sort, take k, then sort those k again. Or two pointers from both ends, shrinking the farther endpoint until k remain.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Binary search the start. Compare x - arr[mid] with arr[mid+k] - x. Moving the window one step right replaces arr[mid] with arr[mid+k]. If that swap gets closer to x (or equally close but we still must move because the left was strictly worse), discard the current start. Copy out arr[lo:lo+k] at the end so the result stays sorted.",
        "why": "The k closest elements in a sorted array form a contiguous segment. Among the n-k+1 candidate segments, as the start slides right the leftmost dropped value grows and the newly included value grows. There is a single crossover where the window becomes the closest; the inequality above finds that crossover. Preferring the left on equality matches the 'smaller value on a tie' rule.",
        "walkthrough": "arr = [1, 3, 5, 7, 9, 11], k = 3, x = 8. Starts 0..3. mid=1, compare x-arr[1]=5 vs arr[4]-x=1, 5>1 so lo=2. mid=2, x-arr[2]=3 vs arr[5]-x=3, not greater, hi=2. Window [5, 7, 9]. For x = 1 every comparison keeps hi sliding to 0, window [1, 3, 5].",
        "complexity": ("O(log(n-k) + k)", "O(k)"),
        "edges": [
            "x smaller than arr[0] or larger than arr[-1] (window sticks to that end)",
            "k == n (the whole array)",
            "k == 1 (the closest single element, left on ties)",
            "Duplicates around x",
        ],
        "mistakes": [
            "Using abs() on both sides in a way that breaks the tie-to-the-left rule",
            "Binary searching for x then expanding with two pointers without handling the expansion cost carefully (still correct, different code)",
            "Returning unsorted closest values",
        ],
        "takeaway": "k closest in a sorted array is a sliding window of length k; binary search its start by comparing the two elements that would enter and leave.",
        "alternatives": "Two pointers: lo=0, hi=n-1, while hi-lo+1 > k drop the farther end (drop hi on a tie). O(n) time, slightly easier to write.",
    },
    99: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
        lo, hi = 1, x // 2
        while lo <= hi:
            mid = (lo + hi) // 2
            square = mid * mid
            if square == x:
                return mid
            if square < x:
                lo = mid + 1
            else:
                hi = mid - 1
        return hi
""",
        "plain": "Compute the integer square root of a nonnegative integer x: the largest integer whose square is still <= x. No floating-point sqrt.",
        "pattern": "Binary search on the integer answer. Search space is [1, x//2] for x >= 2 (because (x//2 + 1)^2 > x for x >= 2). Predicate: mid*mid <= x. That stays true for a prefix of the integers and then flips false, so it is monotonic. The last true mid is hi after a closed search that moves lo past the root.",
        "brute": "Increment i from 0 until (i+1)^2 > x. Linear in sqrt(x).",
        "brute_complexity": ("O(sqrt(x))", "O(1)"),
        "optimal": "Closed binary search. Compare mid*mid to x (Python integers do not overflow). Equal: return mid. Too small: the root is larger. Too big: the root is smaller. When the interval empties, hi is the greatest integer that passed the <= test.",
        "why": "Squares are strictly increasing on nonnegative integers, so there is a unique boundary between i^2 <= x and (i+1)^2 > x. Binary search finds that boundary without scanning.",
        "walkthrough": "x = 27. lo=1, hi=13. mid=7, 49>27, hi=6. mid=3, 9<27, lo=4. mid=5, 25<27, lo=6. mid=6, 36>27, hi=5. lo>hi, return 5 because 5^2=25 <= 27 < 36. For x = 16, some mid hits 4 exactly and returns early. For x = 0 or 1 the fast path returns x.",
        "complexity": ("O(log x)", "O(1)"),
        "edges": [
            "x == 0 and x == 1",
            "Perfect squares",
            "Large x near 2^31 - 1 if you port the code to a fixed-width language (use mid <= x // mid instead of mid*mid)",
        ],
        "mistakes": [
            "Returning lo after the loop; lo has stepped to the first integer whose square exceeds x",
            "Setting hi = x, which still works but wastes probes on huge mid values whose squares immediately overshoot",
            "Using float math and flooring, which fails for large x",
        ],
        "takeaway": "Integer sqrt is a bound search for the last value whose square does not exceed x.",
        "alternatives": "Newton iteration on integers also converges quickly; binary search is easier to prove in an interview.",
    },
    100: {
        "imports": "",
        "helpers": "",
        "code": """# The LeetCode runtime provides guess(num): -1 if pick is lower, 1 if higher, 0 if equal.

class Solution:
    def guessNumber(self, n: int) -> int:
        lo, hi = 1, n
        while lo <= hi:
            mid = (lo + hi) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result < 0:
                hi = mid - 1
            else:
                lo = mid + 1
        return lo
""",
        "plain": "A number from 1 through n has been picked. You query a black-box API `guess(mid)` that returns -1 if mid is higher than the pick, 1 if mid is lower, and 0 if mid is the pick. Recover the pick using as few queries as possible. Do not implement `guess`; the platform provides it.",
        "pattern": "Closed-interval binary search on the value range [1, n]. Predicate is the API's three-way answer, which is monotonic because the hidden number is a single point on a sorted line: all guesses below it return 1, all guesses above it return -1. Each call discards half of the remaining integers.",
        "brute": "Call guess(1), guess(2), ... until you get 0. Up to n API calls.",
        "brute_complexity": ("O(n) guesses", "O(1)"),
        "optimal": "Set lo, hi to the full range. Guess the midpoint. 0: done. Negative: the pick is smaller, hi = mid - 1. Positive: the pick is larger, lo = mid + 1. The API contract matches that sign convention (negative means your guess is too high).",
        "why": "The hidden value partitions the integers into too-low / equal / too-high. That is the same information as comparing against a sorted array element, so the classic discard argument applies. The search space is the candidate values themselves, not indices into an array.",
        "walkthrough": "n = 20, hidden pick = 14. lo=1, hi=20, mid=10, guess(10) returns 1 (too low), lo=11. mid=15, guess(15) returns -1 (too high), hi=14. mid=12, guess(12) returns 1, lo=13. mid=13, guess(13) returns 1, lo=14. mid=14, guess(14) returns 0, done. Each step cut the interval roughly in half.",
        "complexity": ("O(log n) guesses", "O(1)"),
        "edges": [
            "Pick is 1 or n",
            "n == 1",
            "Pick is exactly the first midpoint",
        ],
        "mistakes": [
            "Flipping the meaning of -1 and 1 (the API says -1 when your guess is higher than the pick)",
            "Defining a local guess function that shadows the platform API",
            "Using an open interval and forgetting to test the last remaining value",
        ],
        "takeaway": "Guess-higher-or-lower is binary search on the numeric range, driven by a three-way comparator you do not own.",
    },
}
