"""Content for sprints 046-060."""

PROBLEMS = {
    46: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        best = 0
        for price in prices:
            if price < min_price:
                min_price = price
            profit = price - min_price
            if profit > best:
                best = profit
        return best
""",
        "plain": (
            "Daily prices arrive left to right. You may buy once and sell once on a later day. "
            "Return the largest profit that one trade can make, or zero if every later price is worse."
        ),
        "pattern": (
            "Treat the scan as a window whose right end is always 'today' and whose left end is the "
            "cheapest day seen so far. A new price enters on the right. If it is a new minimum, the "
            "old left bound leaves forever and the window restarts at that cheaper buy. The window is "
            "always valid because the tracked min is from an earlier or equal index, so the sell is "
            "never before the buy."
        ),
        "brute": (
            "For every buy index i, try every sell index j > i and keep the maximum prices[j] - prices[i]. "
            "That compares every ordered pair."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Walk the array once. Keep min_price, the lowest value that has entered so far, and best, "
            "the best profit from selling at any day already visited. For each new price: it enters as "
            "today's candidate sell. If it undercuts min_price, it becomes the new left bound and every "
            "older buy leaves the picture. Otherwise compute price - min_price and update best. No "
            "element is revisited."
        ),
        "why": (
            "Any optimal buy must be the minimum on the prefix that ends at the optimal sell. Tracking "
            "the running min therefore never misses a better pair: if a later sell is the answer, the "
            "min already stored is the best buy for that sell. Resetting the min when a cheaper price "
            "arrives is safe because any future sale would rather buy at that new low than at an older, "
            "higher price."
        ),
        "walkthrough": (
            "prices = [9, 2, 8, 1, 7]. Start min_price = 9, best = 0. "
            "9 enters: profit 0. "
            "2 enters, becomes the new min; the window's left jumps from 9 to 2; profit 0. "
            "8 enters: 8 - 2 = 6, best = 6. Window is [2, 8]. "
            "1 enters and undercuts the min; 2 leaves; window restarts at 1; profit 0, best stays 6. "
            "7 enters: 7 - 1 = 6, best stays 6. Answer 6 (buy at 2 sell at 8, or buy at 1 sell at 7)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "A single price: no trade, profit 0.",
            "Strictly decreasing prices: every window profit is non-positive, answer 0.",
            "The minimum sits on the last day: it never becomes a successful buy.",
            "The maximum sits on the first day: it can only be a buy, never a sell.",
        ],
        "mistakes": [
            "Allowing a sell index before the buy, or resetting min after computing profit incorrectly.",
            "Returning the min-to-max of the whole array instead of a time-respecting pair.",
            "Trying to make two trades; this problem is one transaction only.",
        ],
        "takeaway": (
            "One-pass stock profit is a running window: right end = today, left end = min so far."
        ),
        "alternatives": (
            "Kadane on the adjacent differences (max subarray of daily changes) yields the same number, "
            "because a contiguous run of changes is exactly one buy at the start of the run and one sell at the end."
        ),
    },
    47: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        left = 0
        best = 0
        for right, char in enumerate(s):
            if char in last_seen and last_seen[char] >= left:
                left = last_seen[char] + 1
            last_seen[char] = right
            best = max(best, right - left + 1)
        return best
""",
        "plain": (
            "Find the longest contiguous slice of a string in which every character is unique. "
            "Return that length (zero if the string is empty)."
        ),
        "pattern": (
            "A variable window [left, right] is valid when it contains no repeated character. "
            "The character at right enters. If it already lives inside the window, everything from "
            "left through its previous index must leave: jump left to last_seen[char] + 1. "
            "Invalid means 'this character appears twice in [left, right]'. After the jump, the "
            "window is unique again. last_seen stores the latest index of each character so the jump is O(1)."
        ),
        "brute": (
            "From every start index, grow an end index while a set stays unique, then restart. "
            "Each start can scan the rest of the string."
        ),
        "brute_complexity": ("O(n^2)", "O(min(n, alphabet))"),
        "optimal": (
            "right walks once. On each step s[right] enters the window and last_seen is consulted. "
            "If the previous occurrence is still inside [left, right], slide left just past that "
            "occurrence so the duplicate leaves. Then record last_seen[char] = right and update "
            "best with the current width. Characters between the old left and the new left leave "
            "without being scanned one-by-one because the index map already knows where the clash is."
        ),
        "why": (
            "Once a duplicate appears, any window that still includes the earlier copy is invalid, "
            "and any window that starts even further left is a subset of that invalid range. "
            "Jumping left to last_seen + 1 is therefore the leftmost still-valid start. Because "
            "left only moves forward, each index enters and leaves at most once."
        ),
        "walkthrough": (
            's = "abacb". '
            "a enters: window 'a', last={a:0}, best=1. "
            "b enters: window 'ab', last={a:0,b:1}, best=2. "
            "a enters; last a is 0 which is still in the window, so left jumps to 1 and the first a leaves. "
            "Window is now 'ba', last a=2, best=2. "
            "c enters: window 'bac', best=3. "
            "b enters; last b is 1 which is still in [1,4], so left jumps to 2 and that b leaves. "
            "Window 'acb', best stays 3. Answer 3."
        ),
        "complexity": ("O(n)", "O(min(n, alphabet))"),
        "edges": [
            "Empty string: length 0.",
            "All identical characters: answer 1.",
            "All unique: answer is the full length.",
            "A repeat that sits left of the current window must be ignored (stale last_seen).",
        ],
        "mistakes": [
            "Moving left to last_seen[char] + 1 even when that index is already left of the window, which can shrink left backwards.",
            "Using a set without recording indices, then sliding left one step at a time but forgetting to drop last_seen.",
            "Updating last_seen before checking the previous index, which hides the duplicate.",
        ],
        "takeaway": (
            "Unique-char windows jump left to one past the last sighting of the incoming duplicate."
        ),
        "alternatives": (
            "A frequency map plus a while loop that decrements s[left] until the incoming char's count is 1 "
            "is equivalent; the index-jump version just collapses those left moves into one assignment."
        ),
    },
    48: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = [0] * 26
        left = 0
        max_freq = 0
        best = 0
        for right, char in enumerate(s):
            idx = ord(char) - ord("A")
            counts[idx] += 1
            max_freq = max(max_freq, counts[idx])
            while (right - left + 1) - max_freq > k:
                counts[ord(s[left]) - ord("A")] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
""",
        "plain": (
            "You may rewrite up to k letters in a contiguous slice. After those rewrites, the slice "
            "should be one repeated letter. Return the longest slice you can obtain."
        ),
        "pattern": (
            "The window [left, right] is valid when (window size) - (count of the most frequent letter "
            "in it) <= k: those leftover positions are exactly the ones you would rewrite. "
            "s[right] enters and its count, plus max_freq, is updated. If the window becomes invalid "
            "(too many letters that are not the majority), s[left] leaves until size - max_freq <= k "
            "again. You never need a tighter window than that; you only want the longest valid one."
        ),
        "brute": (
            "For every pair of endpoints, count letters in that slice, take the max frequency, and "
            "accept the slice if its length minus that frequency is at most k."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Expand right through the string. Increment the incoming letter. max_freq is the highest "
            "count seen while expanding (the majority you would keep). While size - max_freq > k, "
            "decrement the letter at left and advance left so the extras leave. Then record the width. "
            "max_freq is allowed to be a historical peak: a strictly longer answer can appear only if "
            "some letter's count beats that peak, which the expand step already tracks."
        ),
        "why": (
            "Inside a window the cheapest way to make every cell the same letter is to keep the current "
            "majority and rewrite the rest. If those rewrites exceed k, the window is too wide and the "
            "left end must leave. Because we only care about the maximum valid width, left never needs "
            "to move backward, and a slightly stale max_freq cannot hide a better answer: any improved "
            "window would require a larger majority count, which would raise max_freq when that letter entered."
        ),
        "walkthrough": (
            's = "BAAAB", k = 1. '
            "B enters: counts B=1, max_freq=1, size-max=0 <= 1, best=1. "
            "A enters: A=1,B=1, size-max=1, best=2. "
            "A enters: A=2, max_freq=2, size-max=1, best=3. "
            "A enters: A=3, max_freq=3, size-max=1, best=4 (rewrite the leading B). "
            "B enters: A=3,B=2, size=5, 5-3=2 > 1, so the first B leaves; left=1, size=4, 4-3=1. best stays 4. "
            "Answer 4."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k = 0: the answer is the longest run of a single letter already in the string.",
            "k >= n: the whole string is always valid.",
            "One distinct letter throughout: answer n regardless of k.",
        ],
        "mistakes": [
            "Using the frequency of s[right] instead of the max frequency in the window.",
            "Forgetting that the k replacements are spent on the minority letters, not on the majority.",
            "Recomputing max_freq from scratch incorrectly after shrinking and then shrinking too far.",
        ],
        "takeaway": (
            "A window can become one letter iff size minus its majority count is at most k."
        ),
        "alternatives": (
            "You may recompute the true max of the 26 counts after every shrink; it is still O(n) and "
            "makes the invariant obvious, at a larger constant factor."
        ),
    },
    49: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        need = [0] * 26
        window = [0] * 26
        for char in s1:
            need[ord(char) - ord("a")] += 1
        width = len(s1)
        for index, char in enumerate(s2):
            window[ord(char) - ord("a")] += 1
            if index >= width:
                outgoing = s2[index - width]
                window[ord(outgoing) - ord("a")] -= 1
            if window == need:
                return True
        return False
""",
        "plain": (
            "Decide whether s2 contains any contiguous block whose letter counts match s1 exactly. "
            "Order inside that block does not matter; it only has to be an anagram of s1."
        ),
        "pattern": (
            "Fixed window of length len(s1). Valid means the 26-bin count of the window equals the "
            "need count of s1. On each step s2[index] enters on the right. When the window would "
            "exceed width, s2[index - width] leaves on the left. After that pair of updates, compare "
            "the two count arrays."
        ),
        "brute": (
            "Sort s1 once. For every start in s2, take the next len(s1) characters, sort them, and "
            "compare. Or generate every permutation of s1 and search; that explodes."
        ),
        "brute_complexity": ("O(n m log m)", "O(m)"),
        "optimal": (
            "Build need from s1. Slide a window of that same length across s2. Increment the entering "
            "letter, and once the window is full, decrement the letter that just left. A match of the "
            "two frequency arrays means the current block is a permutation of s1, so return True. "
            "If the right pointer finishes without a match, return False."
        ),
        "why": (
            "Two strings are permutations of each other iff they have the same character histogram. "
            "A window of exactly len(s1) is the only length that can match that histogram, so shrinking "
            "or growing is unnecessary. Each index of s2 enters once and leaves once."
        ),
        "walkthrough": (
            's1 = "adc", s2 = "dcda". need = {a:1, d:1, c:1}, width = 3. '
            "d enters: window {d:1}. "
            "c enters: {d:1, c:1}. "
            "d enters: {d:2, c:1} against the block 'dcd' — not equal. "
            "a enters and the first d leaves: window {c:1, d:1, a:1}, which equals need. Return True "
            "(the block 'cda')."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "len(s1) > len(s2): impossible, False.",
            "s1 equals s2: True.",
            "Matching counts appear only at the very end of s2.",
            "Repeated letters in s1 that s2 never concentrates into one window: False.",
        ],
        "mistakes": [
            "Using a window longer or shorter than s1.",
            "Decrementing the leaving character before the window has actually reached width.",
            "Comparing sorted slices at every step (correct but slower) and calling it linear.",
        ],
        "takeaway": (
            "Permutation search is a fixed-length frequency window: enter one, leave one, compare counts."
        ),
        "alternatives": (
            "Track a `matched` integer of how many of the 26 bins currently equal need, and update it "
            "on each increment/decrement so you never compare full arrays. Same complexity, tighter inner loop."
        ),
    },
    50: {
        "imports": "",
        "helpers": "",
        "code": """class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t or not s:
            return ""
        need: dict[str, int] = {}
        for char in t:
            need[char] = need.get(char, 0) + 1
        missing = len(need)
        have: dict[str, int] = {}
        left = 0
        best_len = len(s) + 1
        best_start = 0
        for right, char in enumerate(s):
            have[char] = have.get(char, 0) + 1
            if char in need and have[char] == need[char]:
                missing -= 1
            while missing == 0:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                left_char = s[left]
                have[left_char] -= 1
                if left_char in need and have[left_char] < need[left_char]:
                    missing += 1
                left += 1
            # left has left the last valid start; the window is invalid again
        if best_len == len(s) + 1:
            return ""
        return s[best_start : best_start + best_len]
""",
        "plain": (
            "Return the shortest contiguous piece of s that covers every character of t with at least "
            "the required multiplicity. If no piece of s can cover t, return the empty string. Extra "
            "letters in the piece are allowed; missing required letters are not."
        ),
        "pattern": (
            "Variable window with a coverage invariant. s[right] enters; if that letter's have count "
            "just reached need[letter], one more required letter type is satisfied and missing drops. "
            "The window is valid when missing == 0 (every key in need is fully covered). While valid, "
            "record the slice if it is the shortest so far, then s[left] leaves. If that eviction "
            "breaks a need count, missing rises and the window becomes invalid, so you stop shrinking."
        ),
        "brute": (
            "For every pair of endpoints, count letters in s[i:j+1] and check whether that bag covers t. "
            "Keep the shortest covering slice."
        ),
        "brute_complexity": ("O(n^2 * alphabet)", "O(alphabet)"),
        "optimal": (
            "Build need and set missing to the number of distinct keys. Expand right across s. After "
            "each enter, while the window covers t, it is a candidate: store start/length if smaller, "
            "then drop s[left] and advance left. The first time an eviction makes some required letter "
            "fall short, the inner loop stops and right continues. At the end, slice s using the stored "
            "best start and length, or return '' if no valid window ever appeared."
        ),
        "why": (
            "Once a window covers t, any longer window that still includes this range is worse, so you "
            "should shrink from the left as far as coverage allows. The first index that breaks coverage "
            "must stay out; the next useful window will have to pick up a later copy of that letter on "
            "the right. left and right each move at most n times, and missing lets you test coverage in O(1)."
        ),
        "walkthrough": (
            's = "KABCKA", t = "KA". need = {K:1, A:1}, missing = 2. '
            "K enters: have K=1, missing=1. "
            "A enters: have A=1, missing=0. Window 'KA' length 2 is recorded. A is about to stay; "
            "K leaves, have K=0, missing=1. Window is now invalid. "
            "B and C enter; they are not in need. "
            "K enters: have K=1, missing=0. Window 'ABCK' length 4 is worse. Shrink: A leaves (missing=1). "
            "A enters at the end: missing=0 again. Shrink B then C (neither is required) until the "
            "window is 'KA' length 2. Answer 'KA'."
        ),
        "complexity": ("O(n + m)", "O(n + m)"),
        "edges": [
            "t longer than s, or a letter in t that never appears in s: ''.",
            "t is already a prefix or suffix of s: that short slice should win if nothing smaller covers.",
            "Duplicate letters in t: covering one copy is not enough.",
            "Several covering windows of the same length: any shortest is accepted; this code keeps the first.",
        ],
        "mistakes": [
            "Decrementing missing on every extra copy of a letter instead of only when have first hits need.",
            "Shrinking past the last letter that still keeps the window valid and then forgetting to restore missing.",
            "Building the answer string on every shrink instead of storing indices (slow and easy to get wrong).",
            "Treating t as a set and ignoring required counts greater than one.",
        ],
        "takeaway": (
            "Minimum covering window: expand until have meets need, then shrink left until it doesn't."
        ),
        "alternatives": (
            "Filter s down to (index, char) pairs that appear in t before sliding; the window logic is "
            "unchanged but skips letters that can never affect coverage. Helpful when t is tiny and s is huge."
        ),
    },
    51: {
        "imports": "from collections import deque\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        indices: deque[int] = deque()
        result: List[int] = []
        for index, value in enumerate(nums):
            if indices and indices[0] <= index - k:
                indices.popleft()
            while indices and nums[indices[-1]] <= value:
                indices.pop()
            indices.append(index)
            if index >= k - 1:
                result.append(nums[indices[0]])
        return result
""",
        "plain": (
            "Slide a block of exactly k consecutive values across the array. For each placement, "
            "emit the maximum value inside that block. Return the list of those maxima."
        ),
        "pattern": (
            "Fixed window of size k, plus a deque of indices that is strictly decreasing in value. "
            "nums[index] enters. First, any deque head with index <= index - k has left the window "
            "and is popped from the front. Next, any deque tail whose value is <= the incoming value "
            "can never be the max of a future window that also contains the newcomer, so those tails "
            "leave the back. Then push index. Once the window is full (index >= k - 1), the head of "
            "the deque is the max of the current block."
        ),
        "brute": (
            "For each start i, scan nums[i:i+k] for the max. Simple and quadratic."
        ),
        "brute_complexity": ("O(n k)", "O(1)"),
        "optimal": (
            "Maintain a monotonic decreasing deque of indices still inside the window. On each index: "
            "drop the head if it is now outside [index-k+1, index]; drop smaller-or-equal tails; "
            "append the new index. After the first k-1 steps, append nums[deque[0]] to the answer. "
            "Each index is pushed once and popped at most once."
        ),
        "why": (
            "If A sits left of B and A <= B, then A is useless as soon as B enters: any window that "
            "contains A and B has max at least B, and once A leaves, B may still be present. Keeping "
            "only decreasing candidates therefore preserves the true maximum at the front without "
            "scanning the window. Evicting by index keeps the deque inside the current k-block."
        ),
        "walkthrough": (
            "nums = [8, 3, 6, 2, 7], k = 3. "
            "8 enters, deque [0]. "
            "3 enters; 3 < 8 so deque [0,1]. "
            "6 enters; 3 <= 6 so index 1 leaves the back; 8 > 6 so deque [0,2]. Window full: max is 8. "
            "2 enters; head 0 is at index-k (0 <= 1), so 8 leaves the front. 2 < 6, deque [2,3]. Max 6. "
            "7 enters; 2 <= 7 and 6 <= 7 so both tails leave; deque [4]. Max 7. "
            "Answer [8, 6, 7]."
        ),
        "complexity": ("O(n)", "O(k)"),
        "edges": [
            "k = 1: the answer is a copy of nums.",
            "k = n: a single value, the global max.",
            "Strictly decreasing array: the window max is always the leftmost (the one about to expire).",
            "Equal values: the deque must drop <= so older ties leave and do not block a later equal max.",
        ],
        "mistakes": [
            "Storing values in the deque instead of indices, then being unable to tell when the max has left the window.",
            "Using a strictly decreasing check with < instead of <=, which leaves stale equal values at the head.",
            "Forgetting to pop the head when index - k catches up to it.",
        ],
        "takeaway": (
            "Window maxima come from a decreasing index deque: expire the front, beat the back, read the head."
        ),
        "alternatives": (
            "Sparse tables or a block-precomputed range-max query also answer each window in O(1) after "
            "preprocessing, but the deque is the expected interview solution and is strictly linear."
        ),
    },
    52: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window_sum = sum(nums[:k])
        best = window_sum
        for index in range(k, len(nums)):
            window_sum += nums[index] - nums[index - k]
            if window_sum > best:
                best = window_sum
        return best / k
""",
        "plain": (
            "Among every contiguous block of exactly k numbers, return the one with the largest average. "
            "The average is the block sum divided by k, so maximizing the sum is enough."
        ),
        "pattern": (
            "Fixed window of length k. Valid is simply 'the window currently covers k elements' — there "
            "is no extra predicate. nums[index] enters and nums[index - k] leaves; the running sum is "
            "updated by that pair. Track the maximum sum, then divide once at the end."
        ),
        "brute": (
            "For each start, add the next k values from scratch and divide by k."
        ),
        "brute_complexity": ("O(n k)", "O(1)"),
        "optimal": (
            "Sum the first k entries. Then for each later index, add the incoming value and subtract "
            "the value that just slid out of the left edge. Keep the largest sum seen. Return that "
            "sum divided by k as a float."
        ),
        "why": (
            "Every k-length average is proportional to its sum, so comparisons on sums never rank two "
            "windows differently than comparisons on averages. The sliding update reuses k-1 shared "
            "terms instead of rescoring the overlap."
        ),
        "walkthrough": (
            "nums = [3, -1, 8, 2, -4], k = 3. "
            "First window [3, -1, 8] enters as a block, sum = 10, best = 10. "
            "2 enters and 3 leaves: sum = 10 + 2 - 3 = 9. "
            "-4 enters and -1 leaves: sum = 9 + (-4) - (-1) = 6. "
            "best stays 10. Average = 10 / 3."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k equals n: one window, the average of the whole array.",
            "Negative numbers: a smaller-magnitude negative sum can still be the best.",
            "k = 1: the answer is the maximum element as a float.",
        ],
        "mistakes": [
            "Dividing on every step with integer division.",
            "Comparing averages with a running float and accumulating rounding error; compare sums instead.",
            "Off-by-one when subtracting nums[index - k], especially if the first window was not seeded with sum(nums[:k]).",
        ],
        "takeaway": (
            "Fixed-length average is a running sum: enter right, leave left, maximize the sum, divide once."
        ),
    },
    53: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left = 0
        total = 0
        best = len(nums) + 1
        for right, value in enumerate(nums):
            total += value
            while total >= target:
                width = right - left + 1
                if width < best:
                    best = width
                total -= nums[left]
                left += 1
            # after the while, total < target: the window is invalid / too small
        if best == len(nums) + 1:
            return 0
        return best
""",
        "plain": (
            "All numbers are positive. Find the shortest contiguous slice whose sum is at least target. "
            "Return 0 if even the whole array cannot reach it."
        ),
        "pattern": (
            "Variable window on a positive array. nums[right] enters and is added to total. "
            "The window is valid while total >= target. Whenever it is valid, that width is a candidate, "
            "then nums[left] leaves (subtract and advance) to try a shorter slice. As soon as total "
            "drops below target the window is invalid, so you stop shrinking and wait for the next enter."
        ),
        "brute": (
            "For every start, extend end until the running sum hits target (or the array ends) and "
            "record the length."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Expand right, adding each value. While the sum is still at least target, update best with "
            "the current width and peel the left value off. Because every value is positive, peeling "
            "left always decreases the sum, so the inner loop terminates and left never retreats. "
            "If best never changed, return 0."
        ),
        "why": (
            "Positivity makes the sum monotone in the window size: growing right can only help, "
            "shrinking left can only hurt. Therefore the shortest slice ending at a given right is "
            "found by shrinking left until the sum just falls short. Every later right can resume "
            "from that left; going further left would only add extra positive mass you already know "
            "you do not need."
        ),
        "walkthrough": (
            "target = 8, nums = [1, 4, 4, 2, 5]. "
            "1 enters, total=1. "
            "4 enters, total=5. "
            "4 enters, total=9 >= 8: width 3 is a candidate. Left 1 leaves, total=8, still valid, width 2. "
            "Left 4 leaves, total=4 < 8, stop. best=2. "
            "2 enters, total=6. "
            "5 enters, total=11 >= 8: width 3. Left 4 leaves, total=7 < 8, stop. best stays 2. "
            "Answer 2 (the slice [4, 4])."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "No subarray reaches target: return 0, not a sentinel length.",
            "A single element already >= target: answer 1.",
            "The only covering slice is the entire array.",
            "target equals a prefix sum exactly: that prefix length is a candidate.",
        ],
        "mistakes": [
            "Using this shrink-while-valid loop on arrays that contain zeros or negatives; monotonicity dies.",
            "Updating best after shrinking one too far, so the recorded window no longer sums to target.",
            "Returning inf or n+1 instead of 0 when nothing works.",
        ],
        "takeaway": (
            "Positive-sum shortest window: grow right until valid, shrink left while the sum still holds."
        ),
        "alternatives": (
            "Binary search on length plus a prefix-sum check is O(n log n) and does not require positivity "
            "of the two-pointer kind, but for strictly positive nums the sliding window is linear and simpler."
        ),
    },
    54: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        counts: dict[int, int] = {}
        left = 0
        best = 0
        for right, fruit in enumerate(fruits):
            counts[fruit] = counts.get(fruit, 0) + 1
            while len(counts) > 2:
                left_fruit = fruits[left]
                counts[left_fruit] -= 1
                if counts[left_fruit] == 0:
                    del counts[left_fruit]
                left += 1
            best = max(best, right - left + 1)
        return best
""",
        "plain": (
            "A row of trees is numbered by fruit type. You may pick from at most two types, but the "
            "trees you pick must form one contiguous segment. Return how many fruits that longest "
            "segment contains."
        ),
        "pattern": (
            "Longest window with at most 2 distinct keys. fruits[right] enters and its count rises. "
            "The window is invalid while len(counts) > 2. Then fruits[left] leaves until a type's "
            "count hits zero and that key is deleted, restoring exactly two types. Valid windows "
            "are scored by width after the shrink loop."
        ),
        "brute": (
            "For every start, grow end while the set of types has size at most 2, then restart."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Slide right across the row, counting types in a map. Whenever a third type enters, "
            "advance left and drop counts until one type disappears from the map. The remaining "
            "window uses two baskets; record its length. left only moves forward."
        ),
        "why": (
            "If three types are present, every subarray that still includes the leftmost fruit of "
            "the oldest type is invalid. Evicting from the left until a type vanishes is the unique "
            "minimal repair, and any longer valid stretch must start at or after that new left."
        ),
        "walkthrough": (
            "fruits = [1, 1, 2, 3, 2, 2]. "
            "1 enters: {1:1}, valid, best=1. "
            "1 enters: {1:2}, best=2. "
            "2 enters: {1:2, 2:1}, best=3. "
            "3 enters: three keys, invalid. Left 1 leaves (count 1), still three keys; next 1 leaves "
            "and type 1 is deleted. Window [2, 3], two keys. best stays 3. "
            "2 enters: {2:2, 3:1}, best=3. "
            "2 enters: {2:3, 3:1}, best=4. Answer 4 (types 3 and 2 at the tail)."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "One type only: pick the whole row.",
            "Exactly two types throughout: also the whole row.",
            "Every adjacent pair is a new type: answer 2.",
            "Empty input is not expected; a single tree returns 1.",
        ],
        "mistakes": [
            "Leaving a type in the map with count 0, so len(counts) stays too large and the window over-shrinks.",
            "Allowing three keys and only scoring when the third appears, missing the valid prefix.",
            "Resetting left all the way to right instead of sliding, which drops a still-valid tail.",
        ],
        "takeaway": (
            "At-most-K distinct is a window on a frequency map: a new key enters, evict left until a key leaves."
        ),
        "alternatives": (
            "The same template with K = 2 is 'longest substring with at most K distinct characters'. "
            "Keep the map; only the invalid test len(counts) > K changes."
        ),
    },
    55: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        left = 0
        zeros = 0
        best = 0
        for right, value in enumerate(nums):
            if value == 0:
                zeros += 1
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
""",
        "plain": (
            "You are looking at a binary array. You may flip at most k zeros into ones. After those "
            "flips, return the longest run of ones you can create."
        ),
        "pattern": (
            "Longest window that contains at most k zeros (the flips). nums[right] enters; if it is 0, "
            "zeros increases. The window is invalid while zeros > k. Then nums[left] leaves, and if "
            "that value was a 0 the zero-count drops. Once zeros <= k again the window is valid and "
            "its width is a candidate. Ones enter and leave without changing the invalid test."
        ),
        "brute": (
            "For every start, walk right counting zeros; stop when zeros exceed k and record how far you got."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Expand right. Count zeros in the live window. While that count exceeds k, advance left "
            "until a zero exits. The remaining slice can be flipped into all ones, so update best. "
            "Each index is visited at most twice."
        ),
        "why": (
            "Flipping zeros inside a window is exactly spending k on those zeros. Extra zeros make "
            "the window illegal, and because we want the longest legal slice, we only move left far "
            "enough to drop the surplus. Ones are free: they never force a shrink."
        ),
        "walkthrough": (
            "nums = [1, 0, 1, 0, 1, 1, 0], k = 2. "
            "1 enters, zeros=0, best=1. "
            "0 enters, zeros=1, best=2. "
            "1 enters, zeros=1, best=3. "
            "0 enters, zeros=2, best=4. "
            "1 enters, zeros=2, best=5. "
            "1 enters, zeros=2, best=6. "
            "0 enters, zeros=3 > 2: the leading 1 leaves (zeros still 3), then the first 0 leaves "
            "(zeros=2). Window [1,0,1,1,0] is valid, width 5. best stays 6. Answer 6."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k = 0: longest already-consecutive ones (do not keep any zero in the window).",
            "k >= number of zeros: the whole array is valid.",
            "All zeros: answer is min(k, n).",
            "All ones: answer n, even if k is 0.",
        ],
        "mistakes": [
            "Counting ones and capping at k instead of counting zeros.",
            "Shrinking on every step instead of only while zeros > k, which throws away a still-valid window.",
            "Forgetting to decrement zeros when the leaving value is 0.",
        ],
        "takeaway": (
            "Longest ones with k flips is a window with at most k zeros: extra zeros enter, shrink until one leaves."
        ),
        "alternatives": (
            "This is the same shape as 'longest repeating character replacement' with a binary alphabet, "
            "or as fruit-into-baskets with a budget on one specific value (zero) rather than on distinct keys."
        ),
    },
    56: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def numSubarrayProductLessThanK(self, nums: List[int], k: int) -> int:
        if k <= 1:
            return 0
        product = 1
        left = 0
        total = 0
        for right, value in enumerate(nums):
            product *= value
            while product >= k:
                product //= nums[left]
                left += 1
            total += right - left + 1
        return total
""",
        "plain": (
            "The array holds positive integers. Count how many contiguous slices have a product "
            "strictly less than k. Empty slices do not count."
        ),
        "pattern": (
            "Variable window whose product stays < k. nums[right] enters by multiplying. "
            "The window is invalid while product >= k; then nums[left] leaves by integer division "
            "until the product is again < k (or the window is empty). Once valid, every subarray "
            "that ends at right and starts anywhere in [left, right] is a new valid slice, so add "
            "the width to the answer. If k <= 1, no positive product can be strictly smaller, so return 0."
        ),
        "brute": (
            "For every start, multiply forward until the product reaches k, counting the prefixes that stayed below."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Guard k <= 1. Then expand right, multiplying the incoming value. While the product is "
            "at least k, divide out nums[left] and advance left. After the window is legal, add "
            "(right - left + 1) because each choice of start in that range, paired with this right, "
            "is a subarray whose product is < k (products only grow as the window grows, since nums[i] >= 1)."
        ),
        "why": (
            "With positive integers, product is monotone in window size. All illegal prefixes of the "
            "current right have already been trimmed from the left. Every remaining start is legal, "
            "and every discarded start would still be illegal if reattached. The k <= 1 guard avoids "
            "a left pointer that would otherwise race past right while dividing."
        ),
        "walkthrough": (
            "nums = [2, 3, 1, 4], k = 10. "
            "2 enters, product=2 < 10, add 1 (just [2]). "
            "3 enters, product=6, add 2 ([3] and [2,3]). "
            "1 enters, product=6, add 3 ([1], [3,1], [2,3,1]). "
            "4 enters, product=24 >= 10: 2 leaves, product=12 still >= 10; 3 leaves, product=4. "
            "Window is [1, 4]. Add 2 ([4] and [1,4]). Total 8."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "k = 0 or k = 1: return 0 immediately.",
            "A 1 in the array: it can always join a valid window without raising the product.",
            "A value >= k: that singleton is invalid; left will catch up to right+1 and add 0 for that step.",
            "Entire array product already < k: answer is n(n+1)/2.",
        ],
        "mistakes": [
            "Forgetting the k <= 1 shortcut, then dividing until left overshoots right.",
            "Using floating division instead of //=, which wrecks integer products.",
            "Adding 1 per window instead of the count of new subarrays that end at right.",
            "Treating the condition as product <= k rather than strictly less.",
        ],
        "takeaway": (
            "Count subarrays by maintaining a product < k, then add the window width after each shrink."
        ),
    },
    57: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        need = [0] * 26
        window = [0] * 26
        for char in p:
            need[ord(char) - ord("a")] += 1
        width = len(p)
        starts: List[int] = []
        for index, char in enumerate(s):
            window[ord(char) - ord("a")] += 1
            if index >= width:
                outgoing = s[index - width]
                window[ord(outgoing) - ord("a")] -= 1
            if window == need:
                starts.append(index - width + 1)
        return starts
""",
        "plain": (
            "List every start index in s where a block of length len(p) is an anagram of p. "
            "Order inside the block does not matter; the letter counts must match."
        ),
        "pattern": (
            "Same fixed-length frequency window as permutation-in-string. s[index] enters. "
            "When the window is longer than p, s[index - width] leaves. Valid means window counts "
            "equal need counts; then the start index is index - width + 1. Collect every valid start "
            "instead of stopping at the first match."
        ),
        "brute": (
            "Sort p. For every start, sort s[i:i+len(p)] and compare. Or count from scratch at each start."
        ),
        "brute_complexity": ("O(n m)", "O(1)"),
        "optimal": (
            "Build need from p. Slide a window of that length over s, incrementing the incoming letter "
            "and decrementing the outgoing one once the window is full. Whenever the two 26-length "
            "arrays match, append the current start. Return the list (possibly empty)."
        ),
        "why": (
            "An anagram is a permutation, so the histogram test is exact. Overlapping windows share "
            "m-1 characters; updating two bins reuses that overlap. Finding all starts is the same "
            "scan as checking existence, just with a list instead of an early return."
        ),
        "walkthrough": (
            's = "abab", p = "ab". width = 2, need = {a:1, b:1}. '
            "a enters. "
            "b enters: window matches, start 0. "
            "a enters and the first a leaves: window 'ba' still matches, start 1. "
            "b enters and the first b leaves: window 'ab' matches, start 2. "
            "Answer [0, 1, 2]."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "p longer than s: empty list.",
            "p equals s: [0].",
            "No anagram anywhere: [].",
            "Overlapping hits, as in 'abab' / 'ab', must all be reported.",
        ],
        "mistakes": [
            "Recording the right index instead of the start (off by width - 1).",
            "Clearing the window counts instead of subtracting the outgoing character.",
            "Using a set, which cannot see that 'aab' is not an anagram of 'abb'.",
        ],
        "takeaway": (
            "All anagram starts are the permutation window with every match recorded, not just the first."
        ),
        "alternatives": (
            "A rolling difference of 26 bins, or a matched-bin counter, avoids array equality. "
            "Hashing sorted slices is shorter to write and much slower."
        ),
    },
    58: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        always = 0
        extra = 0
        for index, count in enumerate(customers):
            if grumpy[index] == 0:
                always += count
            elif index < minutes:
                extra += count
        best_extra = extra
        for index in range(minutes, len(customers)):
            if grumpy[index] == 1:
                extra += customers[index]
            leave = index - minutes
            if grumpy[leave] == 1:
                extra -= customers[leave]
            if extra > best_extra:
                best_extra = extra
        return always + best_extra
""",
        "plain": (
            "Each minute records how many customers arrived and whether the owner was grumpy. "
            "Non-grumpy minutes always count. The owner may stay not-grumpy for one contiguous "
            "block of `minutes` minutes, which salvages the customers from minutes that would "
            "otherwise have been lost. Return the maximum customers that can be satisfied."
        ),
        "pattern": (
            "Split the answer into a constant part and a fixed window. always is the sum of customers "
            "on already-calm minutes; those never enter the extra window. The extra window of length "
            "minutes only scores customers[i] when grumpy[i] == 1 (the ones the technique can save). "
            "When the window slides, a grumpy minute that enters adds its customers, and a grumpy "
            "minute that leaves subtracts them. Calm minutes enter and leave the extra window as zeros. "
            "Valid extra windows are every placement of that block; pick the maximum extra and add always."
        ),
        "brute": (
            "For every start of a minutes-long technique, sum satisfied customers across the whole day."
        ),
        "brute_complexity": ("O(n * minutes)", "O(1)"),
        "optimal": (
            "First pass: add every calm minute into always, and seed extra with the grumpy customers "
            "inside [0, minutes). Then slide: for each new right edge, add that minute if it is grumpy, "
            "subtract the minute that just left if it is grumpy, and keep best_extra. Return always + best_extra."
        ),
        "why": (
            "Calm minutes are satisfied no matter where the technique sits, so they factor out. "
            "The technique can only change grumpy minutes, and only inside one contiguous block of "
            "fixed length, so the problem reduces to a maximum fixed-window sum over a masked array "
            "(customers where grumpy else 0)."
        ),
        "walkthrough": (
            "customers = [4, 2, 5, 1, 3], grumpy = [1, 0, 1, 1, 0], minutes = 2. "
            "always = 2 + 3 = 5 (the calm minutes). "
            "First extra window covers indices 0-1: only index 0 is grumpy, extra = 4. "
            "Slide to 1-2: 5 enters (grumpy), 4 leaves (grumpy), extra = 5. "
            "Slide to 2-3: 1 enters (grumpy), index 1 leaves but was calm so extra stays 6. "
            "Slide to 3-4: 3 enters calm (0 extra), 5 leaves, extra = 1. "
            "best_extra = 6. Answer 5 + 6 = 11."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "minutes >= n: every grumpy minute can be saved; answer is the total of customers.",
            "minutes = 0 or all calm: extra is 0, answer is always.",
            "All grumpy: answer is the maximum sum of any customers window of length minutes.",
            "A window that covers only calm minutes contributes 0 extra and should lose to a grumpy-heavy window.",
        ],
        "mistakes": [
            "Adding calm customers into the extra window as well, which double-counts them.",
            "Sliding a window of the wrong length (minutes vs minutes-1).",
            "Subtracting a leaving minute that was calm, or failing to subtract one that was grumpy.",
        ],
        "takeaway": (
            "Factor out what is already satisfied; the technique is a max-sum window on the grumpy-only array."
        ),
    },
    59: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:
        nums.sort()
        left = 0
        total = 0
        best = 1
        for right, value in enumerate(nums):
            total += value
            width = right - left + 1
            while value * width - total > k:
                total -= nums[left]
                left += 1
                width = right - left + 1
            best = max(best, width)
        return best
""",
        "plain": (
            "You may increment elements by 1, spending one unit of a budget k per increment. "
            "After at most k increments, as many elements as possible should equal the same value. "
            "Return that maximum frequency. You may only increase, never decrease."
        ),
        "pattern": (
            "Sort, then a window that we will raise to the rightmost value. nums[right] enters and "
            "is added to total. The cost to make every window entry equal to nums[right] is "
            "nums[right] * width - total. The window is valid while that cost <= k, invalid when "
            "it exceeds k. On invalid, nums[left] leaves (subtract from total) until the budget "
            "fits. After sorting, the target is always the current right end because increasing "
            "toward a smaller neighbor cannot beat increasing toward a larger one in the same set."
        ),
        "brute": (
            "Sort, then for every possible target index, greedily take the longest suffix ending "
            "there whose raise-cost fits in k."
        ),
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": (
            "Sort nums. Expand right, keeping a running sum. While nums[right] * (right-left+1) - total "
            "is greater than k, drop nums[left]. The surviving window can all be raised to nums[right], "
            "so its width is a candidate frequency. Because left only advances, the whole scan after "
            "sorting is linear."
        ),
        "why": (
            "The cheapest way to make a set of numbers equal, using only increments, is to raise "
            "them all to the maximum in the set. After sorting, candidate sets are contiguous: "
            "skipping a middle value would only throw away a cheaper increment. The cost formula "
            "target*width - sum is exactly the number of +1 operations. When cost exceeds k, the "
            "leftmost (smallest, most expensive to raise) value should leave first."
        ),
        "walkthrough": (
            "nums = [3, 1, 4, 4], k = 3. Sorted [1, 3, 4, 4]. "
            "1 enters, total=1, cost 1*1-1=0, best=1. "
            "3 enters, total=4, cost 3*2-4=2 <= 3, best=2 (raise 1 to 3). "
            "4 enters, total=8, cost 4*3-8=4 > 3: 1 leaves, total=7, cost 4*2-7=1, best stays 2. "
            "4 enters, total=11, cost 4*3-11=1 <= 3, best=3 (raise 3 to 4, two 4s already). "
            "Answer 3."
        ),
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "k = 0: answer is the highest existing frequency (longest equal run after sort).",
            "k large enough to raise the whole array to max(nums): answer n.",
            "All equal already: answer n.",
            "Single element: 1.",
        ],
        "mistakes": [
            "Forgetting to sort, so the window is not a cheapest-to-raise contiguous group.",
            "Using sum of the window as the cost instead of target*width - sum.",
            "Allowing decrements; the budget cannot lower a number that is already above the target.",
            "Binary-searching the answer without a monotonic check on a sorted prefix.",
        ],
        "takeaway": (
            "Max frequency after k increments: sort, then keep a window whose raise-to-right-end cost fits k."
        ),
        "alternatives": (
            "Binary search on the frequency f and, for each f, test whether some window of length f "
            "has cost <= k. That is O(n log n) as well (sort plus log n passes) but the two-pointer "
            "scan is one pass after sort."
        ),
    },
    60: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        left = 0
        zeros = 0
        best = 0
        for right, value in enumerate(nums):
            if value == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            best = max(best, right - left)
        return best
""",
        "plain": (
            "You must delete exactly one element from a binary array. After that deletion, return "
            "the longest remaining contiguous run of ones. Deleting a one is allowed; if the array "
            "is all ones you still have to delete one of them."
        ),
        "pattern": (
            "Window with at most one zero — the zero is the element you will delete. nums[right] "
            "enters; a 0 raises zeros. Invalid means zeros > 1. Then nums[left] leaves until only "
            "one zero remains. The score is window length minus 1 (the mandatory deletion), i.e. "
            "right - left, not right - left + 1. If the window holds no zero you still subtract one, "
            "which deletes a one. Valid: at most one zero inside; invalid: two or more zeros."
        ),
        "brute": (
            "For each index you might delete, scan the array (or the two sides of that index) for "
            "the longest ones-run that the deletion stitches together."
        ),
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": (
            "Expand right while counting zeros. Whenever a second zero enters, slide left until the "
            "first of those zeros leaves. After the window is legal, candidate length is the number "
            "of ones in it, which equals width - 1 when a zero is present and width - 1 when it is "
            "not (forced deletion). right - left captures both cases. Return that maximum."
        ),
        "why": (
            "Deleting one element can join at most two ones-runs that were separated by a single "
            "zero, or it can shorten an all-ones array by one. A window with two zeros still has a "
            "gap after one deletion, so it is useless. Keeping at most one zero and reporting "
            "width - 1 is exactly 'ones left after the required deletion'."
        ),
        "walkthrough": (
            "nums = [1, 0, 1, 1, 0, 1]. "
            "1 enters, zeros=0, best = 0-0 = 0. "
            "0 enters, zeros=1, best = 1-0 = 1 (delete that zero, one 1 remains). "
            "1 enters, zeros=1, best = 2. "
            "1 enters, zeros=1, best = 3 (window [1,0,1,1], delete the zero). "
            "0 enters, zeros=2: left 1 leaves, then the first 0 leaves, zeros=1. "
            "Window [1,1,0], best stays 3. "
            "1 enters, window [1,1,0,1], best = 5-2 = 3. Answer 3."
        ),
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "All ones: must delete one, answer n - 1.",
            "All zeros: after deleting one zero nothing but zeros remain, answer 0.",
            "A single zero in the middle of ones: answer is n - 1.",
            "Two zeros in a row: the window can keep only one of them; the runs on either side do not join.",
        ],
        "mistakes": [
            "Returning the window length without subtracting the deleted element.",
            "Allowing zero deletions when the array is already all ones (the problem still requires a delete).",
            "Using at most k zeros with k = 0, which forbids keeping a zero you plan to delete.",
            "Confusing this with Max Consecutive Ones III at k = 1: that problem may keep the flipped zero as a one, so its answer is one larger than this when a zero is in the window.",
        ],
        "takeaway": (
            "Delete-one-zero for a ones-run: keep a window with at most one zero and report width minus one."
        ),
        "alternatives": (
            "Record the previous zero index and, at each new zero, the candidate is the gap between "
            "the zero before that and the current index, minus 1. Same linear idea without an explicit left pointer."
        ),
    },
}
