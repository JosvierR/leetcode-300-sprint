"""Content for sprints 031-045."""

PROBLEMS = {
    31: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].casefold() != s[right].casefold():
                return False
            left += 1
            right -= 1
        return True
""",
        "plain": (
            "Decide whether a string reads the same forward and backward after you "
            "throw away every character that is not a letter or digit and ignore case. "
            "Punctuation, spaces, and symbols do not count. The empty filtered string "
            "is a palindrome."
        ),
        "pattern": (
            "A palindrome is defined by pairing characters from the outside in. Two "
            "indices start at the ends of the raw string and walk toward the middle. "
            "Each index skips junk until it lands on an alphanumeric character, then "
            "the pair is compared with casefold. That is the opposite-ends two-pointer "
            "scan, not a sliding window and not a stack of tokens."
        ),
        "brute": (
            "Build a new string that keeps only alphanumeric characters, casefold it, "
            "and compare it to its reverse. Correct, but it allocates a filtered copy "
            "and a reversed copy before doing any real work."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "Place left at index 0 and right at the last index. While they have not "
            "crossed, advance left until it hits an alphanumeric character (or meets "
            "right), and do the same leftward for right. Compare the two characters "
            "with casefold. A mismatch is an immediate no. A match moves both indices "
            "inward and the loop continues. When the pointers meet, every kept pair "
            "matched, so the answer is yes. No extra string is built."
        ),
        "why": (
            "The filtered palindrome is fully determined by the sequence of kept "
            "characters. Pairing the first kept character with the last, the second "
            "with the second-to-last, and so on, is necessary and sufficient. Skipping "
            "non-alphanumeric characters is just walking that sequence without materializing "
            "it. Casefold makes the comparison alphabet-case-blind without changing positions."
        ),
        "walkthrough": (
            "s = 'Ab, c  BA!'. Start left=0 ('A'), right=8 ('!'). Right is not alphanumeric, "
            "so it slides to 7 ('A'). 'A' casefolds equal to 'A'. Advance to left=1 ('b'), "
            "right=6 ('B'). Both alphanumeric and casefold equal. Advance to left=2 (','), "
            "right=5 (' '). Left skips comma and spaces to 4 ('c'); right skips spaces to 4. "
            "Pointers have met, so the remaining middle character does not need a partner. True."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty string or a string of only punctuation: vacuously true",
            "Single alphanumeric character",
            "Mixed case that should still match, e.g. 'Aa'",
            "Digits count as alphanumeric and must pair like letters",
            "All junk in the middle between two matching letters",
        ],
        "mistakes": [
            "Using lower() on the whole string first, then forgetting to skip non-alnum on the copy",
            "Treating underscore as a letter (isalnum is False for '_')",
            "Comparing without case folding so 'A' and 'a' fail",
            "Moving only one pointer after a successful compare, which desynchronizes the pairs",
        ],
        "takeaway": (
            "For a palindrome on a filtered view of a string, skip junk in place with two "
            "pointers instead of building the filtered copy."
        ),
        "alternatives": (
            "Filter into a list of casefolded alphanumeric characters, then check "
            "`filtered == filtered[::-1]`. Same time, extra O(n) memory, simpler to type "
            "if the interviewer is not pressing for constant space."
        ),
    },
    32: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1
        return []
""",
        "plain": (
            "The input is a 1-indexed sorted array of integers. Return the two distinct "
            "positions whose values add to a given target. There is exactly one valid pair, "
            "and you may not reuse the same index. The return values are 1-based."
        ),
        "pattern": (
            "Sorted plus a target sum is the classic inward two-pointer search. The leftmost "
            "value is the smallest unused number, the rightmost is the largest. Their sum "
            "tells you which end is too extreme. A hash map still works, but it ignores the "
            "sorted promise and spends extra memory the interviewer usually wants back."
        ),
        "brute": (
            "For each index i, scan j > i looking for target - numbers[i]. Because the array "
            "is sorted you can binary-search the complement instead of scanning, which is "
            "O(n log n), still slower than a linear two-pointer pass and easier to get "
            "index-off-by-one wrong."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "left starts at 0, right at n-1. Sum the two values. Equal to target: return "
            "left+1 and right+1. Too small: the small end cannot help this large partner, "
            "so increment left. Too large: decrement right. The pointers never cross because "
            "a unique pair exists and the array is nondecreasing. Each step discards one "
            "index forever."
        ),
        "why": (
            "If numbers[left] + numbers[right] < target, every pair that still uses numbers[left] "
            "with a partner at or left of right is even smaller, so left is useless and can be "
            "thrown away. The symmetric argument discards right when the sum is too big. "
            "Monotonicity of the sorted array makes that discard safe."
        ),
        "walkthrough": (
            "numbers = [1, 3, 4, 8, 11], target = 12. left=0 (1), right=4 (11), sum=12. "
            "That is the target, so return [1, 5] in 1-based indices. If the target were 7 "
            "instead: 1+11=12 too big, right moves to 8; 1+8=9 still big, right moves to 4; "
            "1+4=5 too small, left moves to 3; 3+4=7, return [2, 3]."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Pair uses the first and last elements",
            "Pair is two adjacent middle values",
            "Negative numbers in a still-sorted array",
            "Zeros: [0, 0, 3] with target 0 uses the two zeros at distinct indices",
        ],
        "mistakes": [
            "Returning 0-based indices",
            "Allowing left == right, which reuses one element",
            "Moving both pointers after a mismatch instead of the one the sum dictates",
            "Reaching for a hash map and then struggling to explain why extra O(n) space is needed",
        ],
        "takeaway": (
            "On a sorted array, a target sum is solved by shrinking from both ends; the sum "
            "itself tells you which pointer to move."
        ),
    },
    33: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []
        n = len(nums)
        for i in range(n - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return result
""",
        "plain": (
            "Find every unique triplet of values from the array that add to zero. Order "
            "inside a triplet does not matter, and the same three numbers must not appear "
            "twice in the output even if they came from different index combinations. "
            "Values may be reused across different triplets, but not inside one triplet "
            "from the same index."
        ),
        "pattern": (
            "Fix one number, then the remaining problem is Two Sum on a sorted suffix. "
            "Sorting is what makes both the two-pointer search and duplicate-skipping cheap. "
            "Without a sort you would need a hash set of frozen triplets and still risk "
            "O(n^2) extra work to uniquify."
        ),
        "brute": (
            "Three nested loops over distinct indices, insert each sorted triple into a set. "
            "Correct uniqueness, cubic time, and a lot of hashing. Interviewers treat this "
            "as the 'I have not used the sort' answer."
        ),
        "brute_complexity": ("O(n^3)", "O(n)"),
        "optimal": (
            "Sort. For each index i as the first member of the triple, skip i if it repeats "
            "the previous first member, and stop early if nums[i] is already positive (the "
            "rest of a nondecreasing array cannot sum to zero with it). Then run Two Sum II "
            "on the open interval (i, n): left = i+1, right = n-1, looking for -nums[i]. "
            "When a zero sum is found, record it and hop both pointers over any identical "
            "neighbors so the next pair is a new combination."
        ),
        "why": (
            "After sorting, identical values sit in a contiguous block. Emitting a triple "
            "only when i, left, and right each take the first (or next distinct) occurrence "
            "in their block produces each unordered triple once. The two-pointer inner loop "
            "is valid for the same discard reason as Two Sum II: the suffix is sorted. "
            "Fixing i in increasing order also means every triple is generated with its "
            "smallest value in the i slot, which is another way of seeing uniqueness."
        ),
        "walkthrough": (
            "nums = [-5, -2, -1, 0, 1, 3, 4], already sorted. i=-5: search for 5 with "
            "left=-2, right=4. Sums: -2+4=2 < 5, left to -1; -1+4=3 < 5, left to 0; "
            "0+4=4 < 5, left to 1; 1+4=5, record [-5, 1, 4]. Pointers meet. "
            "i=-2: search for 2. left=-1, right=4 → 3 > 2, right to 3; -1+3=2, record "
            "[-2, -1, 3]. Skip nothing (neighbors differ). left=0, right=1 → 0+1=1 < 2, "
            "left collides with right. i=-1: search for 1. left=0, right=4 → 4 > 1, right "
            "slides to 1; 0+1=1, record [-1, 0, 1]. i=0 is nonnegative and remaining values "
            "are nonnegative, so further i cannot form a zero sum. Result: the three triples."
        ),
        "complexity": ("O(n^2)", "O(1)"),
        "edges": [
            "Fewer than three numbers: empty result",
            "All zeros: a single [0, 0, 0] if length >= 3",
            "No triple sums to zero",
            "Many duplicates of the same value that must collapse to one output triple",
            "Triples that share two values but differ in the third",
        ],
        "mistakes": [
            "Forgetting to skip duplicate i, left, or right and returning permutations as distinct",
            "Using left = i instead of i+1 and reusing the same index",
            "Skipping duplicates before recording a hit, which can skip the only copy you need",
            "Not sorting first and then trying to unique with a set of lists (lists are unhashable)",
        ],
        "takeaway": (
            "k-sum on an unsorted array becomes sort once, then nested two-pointer Two Sum, "
            "with an explicit skip over equal neighbors at every fixed index."
        ),
        "alternatives": (
            "For each i, put the suffix into a hash set and look up -(nums[i]+nums[j]) while "
            "scanning j. Still O(n^2) time but O(n) extra space, and uniqueness is messier. "
            "The two-pointer version is the one to write in an interview."
        ),
    },
    34: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            width = right - left
            if height[left] < height[right]:
                area = height[left] * width
                left += 1
            else:
                area = height[right] * width
                right -= 1
            if area > best:
                best = area
        return best
""",
        "plain": (
            "Vertical lines stand at integer x-coordinates 0..n-1. Their heights are given. "
            "Choose two lines that, together with the x-axis, form a container. Water height "
            "is the shorter line; width is the distance between indices. Return the maximum "
            "area among all pairs. You cannot slant the container."
        ),
        "pattern": (
            "Area is min(height[i], height[j]) * (j - i). Width shrinks as indices move inward, "
            "so the only way a narrower pair can win is with a taller limiting side. That "
            "suggests starting at maximum width and discarding the shorter wall, which cannot "
            "improve any remaining pair that still uses it."
        ),
        "brute": (
            "Evaluate every pair (i, j). Correct, quadratic, and what you mention first so "
            "the interviewer knows you understand the area formula before you optimize."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "left = 0, right = n-1. Compute area with the current pair and keep a running "
            "max. Then move the pointer at the shorter line inward (either pointer if they "
            "tie). Repeat until the pointers meet. You never move the taller line by itself, "
            "because that would only shrink width while the min height cannot increase past "
            "the shorter line you just abandoned."
        ),
        "why": (
            "Suppose height[left] <= height[right]. Every container that still uses left with "
            "a right endpoint in (left, right] has width at most the current width and height "
            "at most height[left], so none of them beat the current area. Discarding left is "
            "therefore safe. The argument is symmetric. Ties can move either side; moving the "
            "right pointer is a fine convention."
        ),
        "walkthrough": (
            "height = [2, 1, 5, 3, 4, 2]. left=0 (2), right=5 (2), width=5, area=10, best=10. "
            "Equal heights, move right to 4 (4). Now min(2,4)*4=8, left is shorter so left "
            "becomes 1 (1). min(1,4)*3=3, move left to 2 (5). min(5,4)*2=8, right is shorter "
            "so right becomes 3 (3). min(5,3)*1=3, right becomes 2 and the loop ends. best "
            "stays 10, the full-width pair of two 2-height lines."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Exactly two lines: the answer is simply min * 1",
            "Strictly increasing heights: the best pair often includes the last line",
            "All heights equal: the answer is height * (n-1), found on the first iteration",
            "A very tall middle line that still loses to a wider shorter pair",
        ],
        "mistakes": [
            "Moving the taller pointer, which can skip the true maximum",
            "Using the taller height instead of min when computing area",
            "Off-by-one width (right - left + 1 instead of right - left)",
            "Assuming you must consider every pair that includes the global max height",
        ],
        "takeaway": (
            "When area is min(ends) times width, start at the widest pair and always drop "
            "the shorter end; that end is proven not to appear in a better pair."
        ),
    },
    35: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        left, right = 0, len(height) - 1
        left_max = 0
        right_max = 0
        water = 0
        while left < right:
            if height[left] <= height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1
        return water
""",
        "plain": (
            "An elevation map is given as non-negative bar heights of width 1. Rain falls "
            "and fills every unit that is trapped between taller bars to the left and right. "
            "Water on a bar cannot rise above the lower of the highest wall on its left and "
            "the highest wall on its right. Return the total trapped units. Bars themselves "
            "occupy space, so a bar of height h at a location that could hold m only traps "
            "m - h (or zero)."
        ),
        "pattern": (
            "Each index i traps max(0, min(max_left[i], max_right[i]) - height[i]). Computing "
            "those two running maxima in arrays is linear extra memory. Two pointers collapse "
            "it to O(1) space: the side whose current height is smaller is limited by its own "
            "running max, because the other side already offers a wall at least as tall."
        ),
        "brute": (
            "For every index, scan left for the max wall and scan right for the max wall, "
            "then add the trapped units. O(n^2) and the usual way to derive the formula "
            "before you cache the maxima."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "left and right start at the ends with left_max = right_max = 0. While they have "
            "not crossed, compare height[left] and height[right]. If the left bar is shorter "
            "or equal, the water at left is bounded by left_max: either raise left_max when "
            "this bar is a new left wall, or add left_max - height[left]. Then left += 1. "
            "Otherwise do the symmetric update on the right. Sum as you go."
        ),
        "why": (
            "Water at an index is min(highest wall to its left, highest wall to its right) "
            "minus its own height. When height[left] <= height[right], some bar at or right "
            "of right is at least height[right], which is already >= height[left] and >= "
            "every left_max we have stored. So the min of the two walls for the left index "
            "is exactly left_max. That lets us settle the left index without knowing the "
            "true global right max. The symmetric claim settles the right index."
        ),
        "walkthrough": (
            "height = [3, 0, 2, 0, 4]. left=0, right=4, both maxes 0. 3 <= 4, so left_max "
            "becomes 3, left moves to 1. Now 0 <= 4 and 0 < left_max, water += 3 (total 3), "
            "left to 2. 2 <= 4 and 2 < 3, water += 1 (total 4), left to 3. 0 <= 4, water += 3 "
            "(total 7), left to 4. Pointers meet. Check: bar 1 traps 3, bar 2 traps 1, bar 3 "
            "traps 3, total 7."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty or single-bar map: zero water",
            "Strictly increasing or strictly decreasing: nothing trapped",
            "A valley of zeros between two equal walls",
            "Plateaus: several bars at the same height in the middle of a basin",
            "Leading or trailing zeros that never form a left or right wall",
        ],
        "mistakes": [
            "Using max(left_max, right_max) instead of min as the water ceiling",
            "Updating left_max after adding water, which double-counts the current bar as a wall",
            "Moving both pointers in one step and skipping a valley",
            "Forgetting that water at a bar that equals its bounding max is zero, not negative",
        ],
        "takeaway": (
            "Trapped water at i is min(left wall, right wall) - height[i]; two pointers let "
            "the shorter current side trust its own running max as that min."
        ),
        "alternatives": (
            "Precompute left_max[i] and right_max[i] in two linear passes, then a third pass "
            "adds min(left_max[i], right_max[i]) - height[i]. Same time, O(n) space, easier "
            "to prove. A monotonic stack of indices also works: when a taller bar arrives, "
            "pop the valley and add width * bounded height. The stack is the version to "
            "mention if the interviewer asks for another O(n) approach."
        ),
    },
    36: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums:
            return 0
        write = 1
        for read in range(1, len(nums)):
            if nums[read] != nums[write - 1]:
                nums[write] = nums[read]
                write += 1
        return write
""",
        "plain": (
            "A sorted array may contain repeated values. Compact it in place so each distinct "
            "value appears once, in the original relative order, occupying a prefix of the "
            "array. Return the length k of that prefix. Callers only inspect the first k "
            "slots; whatever is left in the tail is ignored."
        ),
        "pattern": (
            "Sorted duplicates form contiguous runs. A read pointer scans every element; a "
            "write pointer marks the next slot of the unique prefix. This is the in-place "
            "fast/slow partition, not a hash set, because order is already guaranteed and "
            "extra memory is typically forbidden."
        ),
        "brute": (
            "Copy unique values into a new list, then write them back. Easy to get right, "
            "but it uses O(k) extra memory the problem statement usually rules out."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "write starts at 1: the first element is always kept. For each later read index, "
            "compare nums[read] to the last kept value nums[write-1]. If they differ, this "
            "is the start of a new run: copy it to nums[write] and increment write. Equal "
            "values are skipped. Return write as the unique length."
        ),
        "why": (
            "Because the array is sorted, the first time a value appears is the only time "
            "you need to keep it. write-1 is always the rightmost unique so far, so a "
            "comparison against that single cell decides whether the current run is new. "
            "The invariant is: nums[0:write] is the unique prefix of nums[0:read]."
        ),
        "walkthrough": (
            "nums = [1, 1, 2, 2, 3]. write=1. read=1 sees 1 == nums[0], skip. read=2 sees 2 "
            "!= 1, write 2 at index 1, write=2. read=3 sees 2 == nums[1], skip. read=4 sees "
            "3 != 2, write 3 at index 2, write=3. Return 3; prefix is [1, 2, 3]."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty array: return 0",
            "All values unique already: k == n, array unchanged",
            "All values identical: k == 1",
            "Two-element array that is either equal or not",
        ],
        "mistakes": [
            "Comparing nums[read] to nums[read-1] but then writing at read, which does not compact",
            "Starting write at 0 and duplicating the first value, or dropping it",
            "Deleting from a Python list in the loop, which is O(n^2) and shifts indices",
            "Returning the whole array instead of the unique length k",
        ],
        "takeaway": (
            "On a sorted array, unique compaction is a single write pointer that only "
            "advances when the read value differs from the last kept value."
        ),
    },
    37: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        write = 0
        for value in nums:
            if write < 2 or value != nums[write - 2]:
                nums[write] = value
                write += 1
        return write
""",
        "plain": (
            "Same in-place compact-the-prefix setting as the unique-sorted-array problem, "
            "except each value may appear up to twice. A run of five 7s should shrink to "
            "two 7s. Return the new length k; only the prefix of length k is judged."
        ),
        "pattern": (
            "Still sorted, still a write pointer, but the keep-or-skip rule looks two slots "
            "behind instead of one. If the candidate equals the value already sitting at "
            "write-2, a third copy would violate the cap of two."
        ),
        "brute": (
            "Count frequencies, then write each key min(count, 2) times into a new array "
            "and copy back. Extra memory, and it ignores that runs are already contiguous."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "write starts at 0. For each value in order, keep it when the unique-plus-doubles "
            "prefix is still shorter than 2 (the first two elements are always legal) or when "
            "value != nums[write-2]. That second test says 'this would not be a third copy "
            "of the same number.' Copy, increment write, return write at the end."
        ),
        "why": (
            "Invariant: nums[0:write] is a valid at-most-two prefix of the values seen so "
            "far. Because input runs are contiguous, the only way to grow a run past two is "
            "to append a value equal to nums[write-2]. Blocking that append, and no other, "
            "is necessary and sufficient. write < 2 covers the prefix before two slots exist "
            "to compare against."
        ),
        "walkthrough": (
            "nums = [1, 1, 1, 2, 2, 3]. write=0, keep 1 (write=1); keep 1 (write=2); next 1 "
            "equals nums[0], skip; 2 != nums[0], keep (write=3, prefix [1,1,2]); next 2 != "
            "nums[1] (which is 1), keep (write=4, [1,1,2,2]); 3 != nums[2] (2), keep "
            "(write=5). Return 5; prefix [1, 1, 2, 2, 3]."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Length 0, 1, or 2: already valid, return n",
            "A single run longer than 2",
            "Every run already length 1 or 2: array unchanged",
            "Alternating values after a long first run",
        ],
        "mistakes": [
            "Comparing to write-1, which enforces at most one copy instead of two",
            "Using a count variable that is not reset when the value changes",
            "Starting write at 2 without checking n < 2 first",
            "Treating the problem as 'remove all duplicates' from the previous sprint",
        ],
        "takeaway": (
            "To keep at most k copies in a sorted array, write a value only when it differs "
            "from the element k slots behind the write head (here k = 2)."
        ),
        "alternatives": (
            "Track `count` of the current run, reset when the value changes, and write while "
            "count <= 2. Same complexity; the write-2 comparison is shorter and generalizes "
            "cleanly to any k."
        ),
    },
    38: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0
        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write] = nums[read]
                write += 1
        while write < len(nums):
            nums[write] = 0
            write += 1
""",
        "plain": (
            "Reorder an array in place so every zero slides to the end while the relative "
            "order of the nonzero values stays exactly the same. Do not return a new list; "
            "mutate the input. Stability of the nonzeros is required, not just 'zeros last.'"
        ),
        "pattern": (
            "Partition with a write pointer that only accepts nonzeros. After the first pass "
            "the prefix is the stable nonzero sequence; the second pass fills the tail with "
            "zeros. Same fast/slow shape as compacting duplicates, except the predicate is "
            "'not zero' instead of 'not equal to previous.'"
        ),
        "brute": (
            "Build a list of nonzeros, then pad with zeros to length n and copy back. Extra "
            "O(n) memory. Sorting with a custom key also works but destroys relative order "
            "unless the sort is stable and you key only on zeroness — still extra memory "
            "and slower."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "write = 0. Scan read from 0 to n-1. Whenever nums[read] is nonzero, copy it to "
            "nums[write] and increment write. After the scan, write is the count of nonzeros. "
            "Fill nums[write:] with zeros. Overlapping copies are safe because write never "
            "runs ahead of read: you only copy a value onto an already-consumed slot or onto "
            "itself."
        ),
        "why": (
            "The write index is the next position that should hold a nonzero in the final "
            "stable order. Copying each nonzero in the order it appears preserves that order. "
            "Zeros are fully determined once the nonzeros are placed, so they can be painted "
            "on in a second linear fill instead of being swapped around one by one."
        ),
        "walkthrough": (
            "nums = [4, 0, 5, 0, 0, 6]. write=0. read=0 copies 4 onto index 0, write=1. "
            "read=1 is zero, skip. read=2 copies 5 onto index 1, write=2. read=3 and 4 skip. "
            "read=5 copies 6 onto index 2, write=3. Fill indices 3, 4, 5 with 0. Result "
            "[4, 5, 6, 0, 0, 0]."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Already no zeros: first pass copies every element onto itself, second pass is a no-op",
            "All zeros: write stays 0, the whole array is rewritten as zeros",
            "Zeros only at the front or only at the back",
            "Single-element array",
        ],
        "mistakes": [
            "Swapping a zero with the next nonzero in a way that reorders two nonzeros",
            "Collecting nonzeros with a list comprehension and forgetting the in-place requirement",
            "Filling zeros before moving nonzeros, which overwrites values you still need",
            "Returning the array; the LeetCode signature is -> None",
        ],
        "takeaway": (
            "Stable 'push zeros to the end' is compact the keepers leftward, then fill the "
            "tail; do not sort."
        ),
        "alternatives": (
            "Swap nums[write] with nums[read] whenever a nonzero is found, then increment "
            "write. Also O(n)/O(1) and does the zero-fill implicitly. Slightly more writes "
            "when a nonzero is already in place, but one pass."
        ),
    },
    39: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        write = n - 1
        while left <= right:
            left_sq = nums[left] * nums[left]
            right_sq = nums[right] * nums[right]
            if left_sq > right_sq:
                result[write] = left_sq
                left += 1
            else:
                result[write] = right_sq
                right -= 1
            write -= 1
        return result
""",
        "plain": (
            "You are given a nondecreasing array that may contain negatives. Return a new "
            "array of the squares of those values, also sorted nondecreasing. Squaring "
            "folds the negative half onto the positive half, so a naive square-then-sort "
            "works but wastes the existing order."
        ),
        "pattern": (
            "After squaring, the largest values come from the ends: the most negative "
            "number or the most positive. Two pointers on the original ends, filling the "
            "result from the back, always write the larger square next. This is merging "
            "two sorted streams (the squared descending negatives and the squared "
            "ascending positives) without splitting the array."
        ),
        "brute": (
            "Square every element into a new list and call sort. Simple, O(n log n), and "
            "fine if n is tiny. The point of the problem is to beat the sort."
        ),
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": (
            "Allocate result of length n. left = 0, right = n-1, write = n-1. Compare "
            "nums[left]^2 and nums[right]^2. Place the larger at result[write], then move "
            "the pointer that produced it inward and decrement write. Continue until left "
            "passes right. The leftover middle element, if any, is the smallest square "
            "and lands at result[0]."
        ),
        "why": (
            "For a sorted input, |nums[i]| decreases as i moves from 0 toward the first "
            "nonnegative, then increases toward n-1. Therefore the unprocessed remaining "
            "maximum absolute value is always at one of the two ends. Writing maxima from "
            "the back produces a sorted result in one pass."
        ),
        "walkthrough": (
            "nums = [-7, -3, 1, 2, 8]. left=-7, right=8, squares 49 vs 64, write 64 at "
            "index 4, right moves to 2. 49 vs 4, write 49 at index 3, left moves to -3. "
            "9 vs 4, write 9 at index 2, left moves to 1. 1 vs 4, write 4 at index 1, "
            "right moves to 1. left == right, write 1 at index 0. Result [1, 4, 9, 49, 64]."
        ),
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "All nonnegative: the result is just the squares in the same order, filled from the right end still works",
            "All negative: squares come out reversed relative to the input",
            "A single zero, or zeros in the middle",
            "One element",
        ],
        "mistakes": [
            "Filling the result from the front, which would need the smallest square first and is harder to pick",
            "Using left < right and forgetting the last middle element",
            "Comparing the raw values instead of the squares, which treats -7 as smaller than 2 in the wrong direction",
            "Mutating nums in place when the signature asks for a new list",
        ],
        "takeaway": (
            "Squares of a sorted array are largest at the ends; merge from the outside in "
            "and write the result backward."
        ),
    },
    40: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def next_kept(text: str, index: int) -> int:
            skip = 0
            while index >= 0:
                if text[index] == '#':
                    skip += 1
                    index -= 1
                elif skip > 0:
                    skip -= 1
                    index -= 1
                else:
                    return index
            return index

        i, j = len(s) - 1, len(t) - 1
        while True:
            i = next_kept(s, i)
            j = next_kept(t, j)
            if i < 0 and j < 0:
                return True
            if i < 0 or j < 0 or s[i] != t[j]:
                return False
            i -= 1
            j -= 1
""",
        "plain": (
            "Two strings are typed on a keyboard where '#' means backspace. A backspace "
            "erases the previous remaining character if there is one, and does nothing at "
            "the start of the line. Decide whether the two strings produce the same final "
            "text. Compare them using constant extra memory, not by rebuilding both strings."
        ),
        "pattern": (
            "A backspace deletes a character that was written earlier, so the survivors are "
            "easiest to discover from the right: each '#' skips one upcoming (leftward) "
            "kept character. Two reverse pointers plus a skip counter per string simulate "
            "the typing without a stack. That is the O(1)-space two-pointer version of a "
            "stack simulation."
        ),
        "brute": (
            "Replay each string into a stack: push letters, pop on '#'. Compare the two "
            "stacks. Clear and correct, but O(n) extra space, which this sprint is meant "
            "to avoid."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "Start i at the end of s and j at the end of t. To find the next character that "
            "actually remains in a string, walk left: increment skip on '#', decrement skip "
            "and keep walking when skip is positive (that character is deleted), and stop "
            "on a character with skip == 0. After both strings have a candidate, they must "
            "be equal (or both exhausted). Then step one more index left and repeat. A "
            "mismatch or one string running out early is false."
        ),
        "why": (
            "Reading right to left, a run of k backspaces deletes the next k ordinary "
            "characters you meet. Characters beyond that run survive, which is exactly "
            "the final string in reverse. Comparing those surviving characters pairwise "
            "from the tail is necessary and sufficient for equality. The skip counter is "
            "the number of deletions still owed, so you never store the surviving prefix."
        ),
        "walkthrough": (
            "s = 'bx#y#z', t = 'bz'. i starts at 'z', skip 0, keep z. j starts at 'z', keep z. "
            "Match; step left. i is now '#': skip=1, next is 'y' consumed, next is '#': skip=1, "
            "next is 'x' consumed, next is 'b' with skip 0, keep b. j is now 'b', keep b. Match. "
            "Both next_kept calls fall off the left end. True. Final texts are both 'bz'."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Leading backspaces that erase nothing",
            "A string of only '#' characters: empty result",
            "One string empty after processing, the other not",
            "Backspaces that cancel the entire prefix, leaving a suffix that must still match",
            "Identical raw strings that are trivially equal",
        ],
        "mistakes": [
            "Building the cleaned strings and claiming O(1) space",
            "Scanning forward: you cannot know whether a character will be deleted later",
            "Forgetting to consume skip when you pass an ordinary character",
            "Comparing lengths of the raw strings instead of the surviving streams",
        ],
        "takeaway": (
            "Backspaces delete earlier characters, so compare the two strings from the right "
            "with a skip count instead of allocating stacks."
        ),
        "alternatives": (
            "Stack (or a Python list used as one) for each string is the straightforward "
            "O(n) space solution and a good fallback if constant space is not required."
        ),
    },
    41: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
""",
        "plain": (
            "You are given a list of single-character strings. Reverse that list in place. "
            "Do not allocate a second list. The signature returns None; mutation is the "
            "whole problem."
        ),
        "pattern": (
            "The textbook opposite-ends swap. Each pair (i, n-1-i) is exchanged once, then "
            "the pointers step inward. It is the same skeleton as the palindrome scan, "
            "except you write instead of compare."
        ),
        "brute": (
            "s[:] = s[::-1] or building a reversed copy and writing back. Extra O(n) memory, "
            "which the in-place constraint forbids if taken strictly."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "left = 0, right = n-1. While left < right, swap s[left] and s[right], then "
            "left += 1, right -= 1. Stop when the pointers meet (odd length, middle stays) "
            "or cross (even length, every pair swapped)."
        ),
        "why": (
            "Reversal is the permutation that sends i to n-1-i. Those pairs are disjoint "
            "except for a possible middle index, so swapping each pair once implements the "
            "permutation with O(1) extra cells. Stopping at left >= right avoids swapping "
            "a pair twice, which would undo the reversal."
        ),
        "walkthrough": (
            "s = ['c', 'o', 'd', 'e']. Swap indices 0 and 3: ['e', 'o', 'd', 'c']. Swap "
            "indices 1 and 2: ['e', 'd', 'o', 'c']. left=2, right=1, stop."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Empty list",
            "One character: the loop never runs",
            "Even versus odd length (middle character stays put)",
            "Already a palindrome: still swap, and the array looks unchanged",
        ],
        "mistakes": [
            "Using s.reverse() in a setting where you were asked to demonstrate two pointers",
            "Looping while left <= right and swapping the middle element with itself (harmless) or going past it (not harmless if you keep going)",
            "Returning a new reversed list instead of mutating",
            "Off-by-one that leaves the last pair unswapped",
        ],
        "takeaway": (
            "In-place reverse is swap from both ends until the pointers meet; the middle "
            "of an odd-length list is already in the right place."
        ),
    },
    42: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        chars = list(s)
        left, right = 0, len(chars) - 1
        while left < right:
            while left < right and chars[left] not in vowels:
                left += 1
            while left < right and chars[right] not in vowels:
                right -= 1
            chars[left], chars[right] = chars[right], chars[left]
            left += 1
            right -= 1
        return "".join(chars)
""",
        "plain": (
            "Reverse only the vowels in a string. Consonants, digits, and punctuation keep "
            "their positions. Vowels are a, e, i, o, u in either case. The letter y is not "
            "a vowel here. Return a new string because Python strings are immutable."
        ),
        "pattern": (
            "Same inward two-pointer reverse as the full-string reverse, but each pointer "
            "skips non-vowels before swapping. It is the palindrome skip-junk idea applied "
            "as a mutation of a selected subsequence."
        ),
        "brute": (
            "Collect all vowels into a list, reverse that list, then scan the string again "
            "replacing each vowel with the next item from the reversed list. Extra O(vowel "
            "count) memory and two passes. Fine, but the two-pointer swap does it in one "
            "pass over a character array."
        ),
        "brute_complexity": ("O(n)", "O(n)"),
        "optimal": (
            "Turn the string into a list of characters. left and right walk inward. Advance "
            "left until it sits on a vowel (or meets right); decrement right until it sits "
            "on a vowel. Swap those two characters, then step both inward and repeat. Join "
            "the list at the end. Using a set of ten vowel characters makes the membership "
            "test O(1)."
        ),
        "why": (
            "The non-vowel subsequence is already in its final positions. The vowel "
            "subsequence must be reversed. Pairing the first remaining vowel with the last, "
            "and so on, is exactly that reversal. Skipping consonants is how you iterate "
            "the vowel subsequence without extracting it."
        ),
        "walkthrough": (
            "s = 'BAtman'. chars = [B, A, t, m, a, n]. left finds 'A' at index 1, right finds "
            "'a' at index 4. Swap: [B, a, t, m, A, n]. Pointers move to 2 and 3, both "
            "consonants, they meet without another vowel pair. Result 'BatmAn'."
        ),
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "No vowels: the string is unchanged",
            "All vowels: this reduces to a full reverse",
            "A single vowel: nothing to swap",
            "Uppercase and lowercase both count and must keep their case after moving",
            "y is not swapped",
        ],
        "mistakes": [
            "Forgetting uppercase vowels in the set",
            "Treating 'y' as a vowel",
            "Trying to assign into the Python string instead of a list",
            "Swapping even when one pointer landed on a consonant because the skip loops used the wrong bound",
        ],
        "takeaway": (
            "To reverse a subsequence in a string, two pointers skip everything else and "
            "swap only the characters that belong to that subsequence."
        ),
    },
    43: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def validPalindrome(self, s: str) -> bool:
        def is_palindrome(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return is_palindrome(left + 1, right) or is_palindrome(left, right - 1)
            left += 1
            right -= 1
        return True
""",
        "plain": (
            "Check whether a string can become a palindrome after deleting at most one "
            "character. You may delete zero characters (already a palindrome) or exactly "
            "one. You may not rearrange. Unlike Valid Palindrome I, every character counts; "
            "there is no alphanumeric filter."
        ),
        "pattern": (
            "A palindrome scan until the first mismatch. At most one deletion means you get "
            "exactly one chance to skip either the left character or the right character, "
            "then the rest of that range must be a strict palindrome. You do not keep "
            "recursing; a second mismatch after the skip is fatal."
        ),
        "brute": (
            "For every index, delete that character and test whether the remainder is a "
            "palindrome, plus one test with no deletion. O(n^2) palindrome scans. Too slow "
            "once n is tens of thousands, which is the usual constraint."
        ),
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": (
            "Run two pointers from the ends. While characters match, move inward. On the "
            "first mismatch, try two candidate ranges: [left+1, right] (delete left) and "
            "[left, right-1] (delete right). Each candidate is checked with a strict "
            "palindrome helper that is not allowed any further deletion. If either helper "
            "succeeds, return True. If the outer scan never mismatches, return True."
        ),
        "why": (
            "Until the first mismatch the string is already palindromic on the outside, so "
            "those characters must stay. The one allowed deletion must be one of the two "
            "characters that broke the pair; deleting anything further inward cannot fix "
            "this outer mismatch. After that single skip, no more deletions remain, so the "
            "rest is a yes/no palindrome test. Greedy 'always skip the left one' is wrong, "
            "which is why both options are tried."
        ),
        "walkthrough": (
            "s = 'radarr'. Pair r with r, then a with r at left=1, right=4. Skip left and "
            "the slice indices 2..4 is 'dar', which is not a palindrome. Skip right and "
            "indices 1..3 is 'ada', which is. True. For 'abc', the first pair a/c already "
            "mismatches; both remainders 'bc' and 'ab' fail, so False."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Already a palindrome: never take the skip branch",
            "Exactly one extra character in the middle of an odd palindrome",
            "The character to delete is at an end",
            "Two mismatches that cannot be repaired by a single skip",
            "Two-character string that differs: deleting either leaves one character, which is a palindrome",
        ],
        "mistakes": [
            "Skipping non-alphanumeric characters as in problem 125; this problem uses the raw string",
            "Continuing to skip after the first mismatch (that would allow many deletions)",
            "Only trying one of the two skip directions",
            "Slicing the string for each helper call, which quietly becomes O(n^2) memory and time",
        ],
        "takeaway": (
            "At most one deletion on a palindrome is: scan until the first mismatch, then "
            "strictly check both 'skip left' and 'skip right' remainders."
        ),
    },
    44: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        left, right = 0, len(people) - 1
        boats = 0
        while left <= right:
            if people[left] + people[right] <= limit:
                left += 1
            right -= 1
            boats += 1
        return boats
""",
        "plain": (
            "Each person has a weight. A boat carries at most two people, and their combined "
            "weight cannot exceed a limit. Every person must be sent. Return the fewest boats. "
            "You may not put three light people in one boat even if they would fit by weight; "
            "the occupancy cap is two."
        ),
        "pattern": (
            "After sorting, the heaviest remaining person must go in some boat. Pair them "
            "with the lightest remaining person if they jointly fit; otherwise they go alone. "
            "Two pointers on the sorted array implement that greedy pairing. This is not a "
            "knapsack; the two-person cap makes the greedy choice locally obvious."
        ),
        "brute": (
            "Search all partitions of the people into pairs and singles, checking weight. "
            "Exponential. Mention it only to justify greed: the search space is pairing."
        ),
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": (
            "Sort weights ascending. left is the lightest unused person, right the heaviest. "
            "Always board the person at right. If people[left] + people[right] <= limit, "
            "board left too and increment left. Always decrement right and increment the "
            "boat counter. When left == right, the last person still needs a boat; the "
            "<= in the loop covers that singleton."
        ),
        "why": (
            "The heaviest remaining person is the hardest to pair. If they cannot sit with "
            "the current lightest, they cannot sit with anyone, so a solo boat is forced. "
            "If they can sit with the lightest, sending that pair is optimal: the lightest "
            "is the person most able to share, and saving them for later cannot reduce the "
            "boat count (they would only pair with someone easier). Sorting makes 'lightest' "
            "and 'heaviest' the two ends of the unused range."
        ),
        "walkthrough": (
            "people = [5, 3, 2, 2, 1], limit = 6. Sorted [1, 2, 2, 3, 5]. 1+5=6, they share "
            "a boat; left=1, right=3, boats=1. 2+3=5 <= 6, they share; left=2, right=2, "
            "boats=2. left == right, the remaining 2 goes alone, boats=3. Three boats."
        ),
        "complexity": ("O(n log n)", "O(1)"),
        "edges": [
            "Everyone heavier than limit/2: no pairs, answer is n",
            "Everyone pairs perfectly with someone",
            "One person whose weight equals limit, plus many light people",
            "n == 1",
            "All weights equal to limit (solo boats) or equal to limit/2 (pairs if even n)",
        ],
        "mistakes": [
            "Trying to seat more than two people when several light weights sum to under the limit",
            "Looping while left < right and forgetting the last leftover person",
            "Pairing heaviest with next-heaviest instead of lightest",
            "Not sorting, then assuming the input ends are already min and max",
        ],
        "takeaway": (
            "With a two-person boat limit, sort and always try lightest-plus-heaviest; if "
            "they do not fit, the heaviest takes a boat alone."
        ),
    },
    45: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        result: List[List[int]] = []
        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                left, right = j + 1, n - 1
                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]
                    if total == target:
                        result.append([nums[i], nums[j], nums[left], nums[right]])
                        left += 1
                        right -= 1
                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1
                    elif total < target:
                        left += 1
                    else:
                        right -= 1
        return result
""",
        "plain": (
            "Find every unique quadruplet of values that add to a given target. Indices must "
            "be distinct; the same four numbers in a different order are the same quadruplet. "
            "The array is not sorted on input. Python integers do not overflow, so the sum "
            "can be written directly."
        ),
        "pattern": (
            "General k-sum: sort, then nest k-2 loops that fix prefixes, and finish with the "
            "Two Sum II two-pointer scan. 4Sum is two nested fixed indices plus that inner "
            "pair search. Duplicate skipping at i, j, left, and right is the same discipline "
            "as 3Sum, one level deeper."
        ),
        "brute": (
            "Four nested loops over distinct indices and a set of sorted tuples. O(n^4) and "
            "painful uniqueness. Useful only as the correctness spec."
        ),
        "brute_complexity": ("O(n^4)", "O(n)"),
        "optimal": (
            "Sort. Outer i from 0 to n-4, skip if nums[i] repeats nums[i-1]. Inner j from "
            "i+1 to n-3, skip if j is not the first index after i and nums[j] repeats "
            "nums[j-1]. Then two pointers on (j+1, n-1) looking for target - nums[i] - nums[j]. "
            "On a hit, record the four values, move both pointers, and hop over equal "
            "neighbors. On a miss, move left up if the sum is short, right down if it is large."
        ),
        "why": (
            "Sorting gives a monotonic inner range, so two pointers find all pairs that "
            "complete a fixed (i, j) in linear time. Emitting quadruplets in nondecreasing "
            "index order of a sorted array, and skipping any index that repeats the previous "
            "choice at that nesting level, yields each multiset of four values once. Python's "
            "unlimited ints mean we do not need a wider type for the four-way add; in Java "
            "or C++ that sum would be a long."
        ),
        "walkthrough": (
            "nums = [2, 1, 0, -1, -2, 3, -3], target = 0. Sorted [-3, -2, -1, 0, 1, 2, 3]. "
            "i=-3, j=-2: need 5. Inner sums climb -1+3, 0+3, 1+3, then 2+3=5, record "
            "[-3,-2,2,3] and the pointers meet. i=-3, j=-1: need 4. 0+3=3, then 1+3=4, "
            "record [-3,-1,1,3]; after the hop the pointers meet. i=-3, j=0: need 3. "
            "1+3=4 too big, 1+2=3, record [-3,0,1,2]. i=-2, j=-1: need 3. 0+3=3 records "
            "[-2,-1,0,3], then 1+2=3 records [-2,-1,1,2]. Later prefixes miss or duplicate. "
            "Five unique quadruplets."
        ),
        "complexity": ("O(n^3)", "O(1)"),
        "edges": [
            "Fewer than four numbers: empty result",
            "All zeros with target 0: a single [0,0,0,0] if length >= 4",
            "Target far below the four smallest or far above the four largest: empty after sort",
            "Duplicates that would otherwise emit the same quadruplet many times",
            "Mix of large positives and negatives whose partial sums look tempting but miss",
        ],
        "mistakes": [
            "Skipping j with `if nums[j] == nums[j-1]` even when j == i+1, which drops a legal pair of equal values such as two zeros",
            "Reusing an index by starting left at j instead of j+1",
            "Worrying about 32-bit overflow in Python and complicating the sum",
            "Sorting each recorded quadruplet at the end instead of skipping dups during the scan",
        ],
        "takeaway": (
            "4Sum is 3Sum with one extra fixed index: sort, skip duplicates at every level, "
            "and finish with two pointers. Python needs no overflow dance."
        ),
        "alternatives": (
            "A hash set of pairs for the last two numbers is possible but uses extra memory "
            "and makes uniqueness harder. For a general k-sum, recurse: fix one value, solve "
            "(k-1)-sum on the suffix, and bottom out at two pointers when k == 2."
        ),
    },
}
