"""Content for sprints 151-170."""

PROBLEMS = {
    151: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap: List[int] = []
        for value in nums:
            heapq.heappush(heap, value)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]
""",
        "plain": "Given an unordered array, return the k-th largest value. k = 1 is the maximum; k = n is the minimum. Duplicates count as separate ranks: in [5, 5, 4], the 2nd largest is 5, not 4.",
        "pattern": "A min-heap of size k stores the k largest values seen so far. The root is the smallest of those k, which is exactly the current k-th largest. Anything smaller than the root cannot be in the final top k, so it is discarded.",
        "brute": "Sort descending and pick index k-1. Correct, always O(n log n), and fine when n is tiny. You do more ordering work than the problem asks for.",
        "brute_complexity": ("O(n log n)", "O(1)"),
        "optimal": "Push every value into a min-heap. Whenever the heap grows past k, pop the root. After one pass the heap holds the k largest elements and the root is the k-th largest. Equivalent one-liner: heapq.nlargest(k, nums)[-1], which is the same size-k heap under the hood.",
        "why": "The k-th largest is the minimum of the k largest numbers. A min-heap of size k maintains that set: a new value belongs in the set only if it exceeds the current minimum, in which case that minimum is no longer among the k largest. After n insertions the invariant is global.",
        "walkthrough": "nums = [7, 2, 9, 4, 8], k = 2. Heap starts empty.\n7 -> [7]\n2 -> [2, 7], size 2\n9 -> [2, 7, 9], pop 2 -> [7, 9]\n4 -> [4, 7, 9], pop 4 -> [7, 9]\n8 -> [7, 8, 9], pop 7 -> [8, 9]\nRoot 8 is the 2nd largest. The discarded 7, 4, 2 were never able to stay among the top two.",
        "complexity": ("O(n log k)", "O(k)"),
        "edges": [
            "k = 1: heap keeps only the running maximum (as a size-1 min-heap).",
            "k = n: the heap never pops; the root is the global minimum.",
            "Duplicates: two equal values both occupy heap slots because rank counts multiplicity.",
            "Negatives mixed with positives; comparison is numeric, not absolute value.",
        ],
        "mistakes": [
            "Using a max-heap of all n elements and popping k times: extra memory and you still pay log n, not log k.",
            "Returning heap[-1] or max(heap) instead of the root; in a size-k min-heap the answer is heap[0].",
            "Off-by-one on k: k-th largest is not the k-th smallest unless you convert k to n-k+1.",
            "Quickselect without a careful partition, then failing on duplicates or already-sorted input.",
        ],
        "takeaway": "The k-th largest is the min of a size-k min-heap; nlargest is the same idea packaged.",
        "alternatives": "Quickselect (Hoare/Lomuto partition toward index n-k) is average O(n) and is the preferred interview algorithm if you handle pivot choice and duplicate values carefully; worst case is O(n^2) unless you add randomization or median-of-medians. Full sort is the honest fallback.",
    },
    152: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap: List[tuple] = []
        for x, y in points:
            dist = x * x + y * y
            heapq.heappush(heap, (-dist, x, y))
            if len(heap) > k:
                heapq.heappop(heap)
        return [[x, y] for _, x, y in heap]
""",
        "plain": "From a list of 2D points, return k of them whose Euclidean distance to the origin is smallest. Ties may be broken arbitrarily. You only need the points, not the distances.",
        "pattern": "Same size-k heap as k-th largest, but the key is squared distance. Python's heapq is a min-heap, so store -dist to evict the farthest point when the heap overflows. Squaring avoids sqrt and preserves order.",
        "brute": "Sort every point by x^2+y^2 and slice the first k. Correct, O(n log n), extra work if k is much smaller than n.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Walk the points. Push (-(x*x+y*y), x, y) onto a heap. If size exceeds k, pop; the pop removes the current farthest because -dist is smallest for the largest dist. The heap's k surviving tuples are a valid answer in any order. heapq.nsmallest(k, points, key=lambda p: p[0]*p[0]+p[1]*p[1]) is the same bound with less code.",
        "why": "Among n points, the k closest are the complement of the n-k farthest. A max-heap of size k on distance keeps 'the closest k so far' and drops a point the moment a closer one appears that pushes size past k. Squared Euclidean is monotonic in Euclidean, so the ranking is identical.",
        "walkthrough": "points = [[1, 3], [-2, 2], [2, 2], [0, 1]], k = 2. Distances: 10, 8, 8, 1.\nPush (-10, 1, 3).\nPush (-8, -2, 2). Heap size 2.\nPush (-8, 2, 2), size 3, pop (-10, 1, 3) — (1, 3) was farthest.\nPush (-1, 0, 1), size 3, pop one of the dist-8 points.\nSurvivors: (0, 1) and one of (-2, 2) or (2, 2), which are exactly the two closest.",
        "complexity": ("O(n log k)", "O(k)"),
        "edges": [
            "k = 1: return the single nearest point.",
            "k = n: return every point; the heap never evicts.",
            "A point on the origin [0, 0] is always among the closest.",
            "Two points the same distance: either may occupy the last heap slot.",
        ],
        "mistakes": [
            "Comparing with sqrt or with abs(x)+abs(y) (Manhattan) instead of squared Euclidean.",
            "Storing +dist on a min-heap of size k, which keeps the farthest k instead of the closest k.",
            "Returning the heap tuples including the distance key.",
            "Mutating the input list's order as if the answer had to stay sorted by distance; any order is accepted.",
        ],
        "takeaway": "K closest points is a size-k max-heap on squared distance, or nsmallest with that key.",
        "alternatives": "Quickselect on squared distance is average O(n) and worth mentioning. Sorting is the clean fallback. A min-heap of all n points popped k times is O(n + k log n) after heapify and uses more memory.",
    },
    153: {
        "imports": "import heapq",
        "helpers": "",
        "code": """class MedianFinder:
    def __init__(self):
        self.lo = []
        self.hi = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lo, -num)
        heapq.heappush(self.hi, -heapq.heappop(self.lo))
        if len(self.hi) > len(self.lo):
            heapq.heappush(self.lo, -heapq.heappop(self.hi))

    def findMedian(self) -> float:
        if len(self.lo) > len(self.hi):
            return float(-self.lo[0])
        return (-self.lo[0] + self.hi[0]) / 2.0
""",
        "plain": "Stream integers one at a time and, after any prefix, return the median of everything seen so far. For an odd count the median is the middle value; for an even count it is the average of the two central values. Queries interleave with insertions, so you cannot afford to sort from scratch each time.",
        "pattern": "Two heaps split the stream into a lower half and an upper half. lo is a max-heap (values negated) of the smaller numbers; hi is a min-heap of the larger numbers. The median is either lo's max, or the average of lo's max and hi's min. Rebalance so lo has the same size as hi, or one extra.",
        "brute": "Keep an array, append, sort, and read the middle. Each findMedian is O(n log n), which dies on a long stream.",
        "brute_complexity": ("O(n log n) per query", "O(n)"),
        "optimal": "On addNum: push onto lo (as -num), then move lo's current max into hi. If hi now has more elements than lo, move hi's min back onto lo. That leaves lo.size == hi.size or lo.size == hi.size + 1. findMedian: if lo is larger, return -lo[0]; otherwise return the average of -lo[0] and hi[0]. Always use 2.0 so the even case is a float.",
        "why": "Every new value is first forced through lo then into hi, which guarantees it lands in the correct half relative to the previous split: anything that belonged in the lower half will be popped back. Size rebalancing restores the invariant that lo holds the lower half (possibly one extra). Under that invariant the two roots are exactly the one or two middle values of the sorted stream, so the median is a peek, not a scan.",
        "walkthrough": "add 1: push lo, move to hi, hi is bigger so move back. lo=[-1], hi=[]. Median 1.\nadd 5: push -5 onto lo, move 5 into hi. lo=[-1], hi=[5]. Even: (1+5)/2 = 3.0.\nadd 2: push -2 onto lo, move 2 into hi which becomes [2, 5]; hi is bigger, move 2 back. lo=[-2, -1], hi=[5]. Odd: median 2.\nadd 6: push -6 onto lo, move 6 into hi. lo=[-2, -1], hi=[5, 6]. Even: (2+5)/2 = 3.5.\nThe lower heap always holds the small half; the upper heap the large half; the roots sit on the cut.",
        "complexity": ("O(log n) add, O(1) find", "O(n)"),
        "edges": [
            "A single element: lo has size 1, hi is empty, median is that element.",
            "Even count: must average two ints; integer division would truncate.",
            "All values equal: both heaps fill with the same number; median is that number.",
            "Strictly decreasing stream: every insert still migrates through both heaps and rebalances.",
            "Negatives: negation for the max-heap is not the same as the value's sign; -(-3) must recover 3.",
        ],
        "mistakes": [
            "Forgetting to negate twice (store -num, read -lo[0]); a min-heap used as a max-heap without negation is wrong.",
            "Allowing |len(lo)-len(hi)| to exceed 1, so the roots are no longer the middle.",
            "Pushing only onto one heap and never migrating, so a large value stuck in lo corrupts the max.",
            "Returning an int for the even case, or averaging with // .",
            "Comparing heap tops without accounting for lo being negated.",
        ],
        "takeaway": "Stream median is a max-heap of the low half plus a min-heap of the high half; rebalance sizes so the roots are the middle.",
        "alternatives": "An insertion-sorted list (bisect) is O(n) per add and O(1) find — simpler, slower on large streams. An indexable Fenwick/segment tree on compressed values also works but is overkill in an interview.",
    },
    154: {
        "imports": "from collections import Counter\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_f = max(counts.values())
        n_max = sum(1 for freq in counts.values() if freq == max_f)
        return max(len(tasks), (max_f - 1) * (n + 1) + n_max)
""",
        "plain": "You must run a list of CPU tasks. The same letter may not run again until n other slots have passed (idle or a different letter). Return the fewest slots needed to finish every task, including idles.",
        "pattern": "The bottleneck is the most frequent letter: it forces (max_f - 1) gaps of width n, plus a final run of every letter that shares that frequency. If other tasks fill those gaps, idle time collapses and the answer is just the number of tasks.",
        "brute": "Simulate slot by slot with a max-heap of remaining counts and a cooldown queue of (ready_time, task). Each slot pick the currently available highest count. Correct but easy to get the cooldown off by one.",
        "brute_complexity": ("O(slots * u log u)", "O(u)"),
        "optimal": "Count frequencies. Let max_f be the highest count and n_max how many letters share it. A tight layout is (max_f - 1) frames of size (n + 1), then n_max tasks in the last frame: (max_f - 1) * (n + 1) + n_max. If that is smaller than len(tasks), other tasks already filled every idle, so return len(tasks).",
        "why": "Place A, the most frequent task, at positions 0, n+1, 2(n+1), ... . Between two A's there are exactly n slots that must not be A. Other tasks (and leftover copies of the second-most-frequent letters) occupy those slots. When several letters share max_f they all sit in every frame including the last, which is why n_max is added. You cannot do better than this skeleton, and you cannot do worse than 'no idle at all', hence the max with len(tasks).",
        "walkthrough": "tasks = ['A', 'A', 'A', 'B', 'B', 'C'], n = 2. max_f = 3, n_max = 1. Formula (3-1)*(2+1)+1 = 7, len = 6, answer 7.\nSkeleton: A _ _ A _ _ A. Fill B then C: A B C A B _ A. One idle remains.\nIf the input were six distinct letters, formula would undershoot and max(len, ...) would return 6 with zero idle.",
        "complexity": ("O(u)", "O(u)"),
        "edges": [
            "n = 0: no cooling, answer is len(tasks).",
            "All tasks the same letter: answer is (count-1)*(n+1)+1.",
            "Two letters tied for max frequency: n_max = 2 fills the last frame with both.",
            "More filler tasks than idle holes: formula < len(tasks), return len(tasks).",
        ],
        "mistakes": [
            "Forgetting n_max and using (max_f-1)*(n+1)+1 even when two letters share the max count.",
            "Returning the formula without max(..., len(tasks)), which undercounts when idles are fully filled.",
            "Using n instead of n+1 as the frame width.",
            "Heap simulation that cools for n slots including the task's own slot, off by one.",
        ],
        "takeaway": "Task scheduler is max(len(tasks), (max_f-1)*(n+1)+how-many-hit-max_f).",
        "alternatives": "Greedy simulation: max-heap of counts, each round pop up to n+1 distinct tasks, decrement, push leftovers back. The number of rounds times (n+1), minus unused slots in the last round, matches the formula.",
    },
    155: {
        "imports": "import heapq\nfrom collections import defaultdict\nfrom typing import List",
        "helpers": "",
        "code": """class Twitter:
    def __init__(self):
        self.clock = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.clock, tweetId))
        self.clock += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        people = set(self.following[userId])
        people.add(userId)
        heap: List[tuple] = []
        for uid in people:
            for time, tweet_id in self.tweets[uid][-10:]:
                heapq.heappush(heap, (-time, tweet_id))
        feed: List[int] = []
        while heap and len(feed) < 10:
            feed.append(heapq.heappop(heap)[1])
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
""",
        "plain": "Design a tiny Twitter: users post tweets, follow and unfollow others, and a news feed returns the 10 most recent tweets from a user plus the people they follow, newest first. A user always sees their own posts. Follow relations are one-way.",
        "pattern": "Each user owns a time-stamped tweet list. A global clock totally orders posts. Followers live in a set per user. The feed is a k-way merge of a few short tails: take up to 10 recent tweets from each relevant user and extract the 10 largest timestamps with a heap.",
        "brute": "On each getNewsFeed, scan every tweet ever posted, filter by follow set, sort by time. Correct, but the scan grows without bound.",
        "brute_complexity": ("O(T log T) per feed", "O(T + F)"),
        "optimal": "postTweet appends (clock, tweetId) onto that user's list and bumps the clock. follow adds followeeId to followerId's set, ignoring self-follows. unfollow uses discard so a missing edge is a no-op. getNewsFeed unions the follow set with the user, pushes each person's last 10 tweets onto a max-heap keyed by -time, and pops until 10 ids are collected.",
        "why": "A global monotonic clock makes recency a single integer, so merging by timestamp is well-defined even when users post at 'the same moment' in real time. Capping each contributor at 10 tweets is enough because the feed cannot contain more than 10 items; older posts from one user cannot outrank those 10. Including the user in the people set is the 'see your own tweets' rule. discard on unfollow keeps the structure safe when the edge never existed.",
        "walkthrough": "u1 posts 101 (t=0), u2 posts 102 (t=1), u1 follows u2, u1 posts 103 (t=2).\ngetNewsFeed(u1): people {1, 2}; candidates (2, 103), (0, 101), (1, 102). Heap pops 103 then 102 then 101. Feed [103, 102, 101].\nu1 unfollows u2. Next feed only {1}: [103, 101].\nA later getNewsFeed(u2) is just u2's own [102] because u2 never followed u1.",
        "complexity": ("O(1) post/follow; O(u log u) feed", "O(T + F)"),
        "edges": [
            "Feed of a user who has never posted and follows nobody: empty list.",
            "Unfollow a user you never followed: no error.",
            "Follow yourself: ignored; own tweets are already included.",
            "More than 10 tweets among the follow graph: only the newest 10 ids, newest first.",
            "A followee with hundreds of tweets: only their last 10 can enter the heap.",
        ],
        "mistakes": [
            "Sorting by tweetId instead of the clock; ids are not recency.",
            "Forgetting to include the user's own tweets in the feed.",
            "Using remove instead of discard on unfollow and crashing when the edge is absent.",
            "Returning oldest-first because the heap used +time instead of -time.",
            "Mutable default dict/list bugs if someone writes following = {} on the class.",
        ],
        "takeaway": "Design Twitter is per-user tweet logs plus a follow set; the feed is a heap merge of a few short tails by timestamp.",
        "alternatives": "Merge like k sorted lists: push only each user's latest tweet, then walk backward along that user's list as you pop. Same 10-item cap, fewer heap entries when someone has a long history.",
    },
    156: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-weight for weight in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            if first != second:
                heapq.heappush(heap, -(first - second))
        return -heap[0] if heap else 0
""",
        "plain": "Smash the two currently heaviest stones repeatedly. Equal weights both vanish; otherwise a stone of weight |a-b| is thrown back. Return the last remaining weight, or 0 if nothing is left.",
        "pattern": "Repeated 'take the two largest' is a max-heap. Python only ships a min-heap, so negate every weight. Each smash is two pops and at most one push.",
        "brute": "At every step scan for the two largest, remove them, maybe append the difference. O(n) per smash, O(n) smashes.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "Negate, heapify, then while two or more stones exist pop the two smallest negated values (the two heaviest). If they differ, push -(first-second). A leftover heap of one is the answer (negate back); an empty heap means 0.",
        "why": "The process is defined in terms of current maxima, so a heap maintains the only order the problem cares about. Equal stones disappear because the difference is zero and we do not push. The sign flip is purely an API adapter; comparisons on negated values reverse correctly.",
        "walkthrough": "stones = [6, 4, 3, 2]. Heap [-6, -4, -3, -2].\nPop 6 and 4, push -2. Heap [-3, -2, -2].\nPop 3 and 2, push -1. Heap [-2, -1].\nPop 2 and 1, push -1. Heap [-1].\nLast weight 1. If the last smash had been 2 and 2, the heap would be empty and the answer 0.",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "One stone: no smash, return its weight.",
            "Two equal stones: both vanish, return 0.",
            "All stones equal: pairwise annihilation down to 0 or 1 stone of that weight depending on parity of the count.",
            "Already sorted vs unsorted: heapify does not need a prior sort.",
        ],
        "mistakes": [
            "Using a min-heap of raw weights, so you smash the lightest pair.",
            "Pushing a zero-difference stone, which pollutes later pops.",
            "Forgetting to negate on the way out: returning heap[0] which is negative.",
            "Sorting once and then smashing from the end of a list without re-establishing order after a push.",
        ],
        "takeaway": "Last stone weight is a max-heap (via negation): always smash the two current maxima.",
    },
    157: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda iv: iv[0])
        merged = [intervals[0][:]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged
""",
        "plain": "You are given closed intervals [start, end]. Overlapping or touching intervals should become one interval covering their union. Return the minimal list of disjoint intervals that covers exactly the same points, sorted by start.",
        "pattern": "Sort by start time, then scan once. The only interval that can overlap the next one is the last interval already emitted, because every earlier interval ended before that last start.",
        "brute": "Repeatedly scan the whole list for any overlapping pair and replace them with their union until nothing changes. Correct, quadratic, painful to implement without missing a pair.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "Sort by start. Seed merged with a copy of the first interval. For each following [start, end], if start <= merged[-1][end], extend that end to max(old end, end). Otherwise append a new interval. Copying the first interval avoids mutating the input.",
        "why": "After sorting by start, overlaps are nested or chained along a line: if A starts before B and A does not reach B, nothing later that starts after B can reach back into A. So a single running tail is a sufficient merge target. Using <= treats touching endpoints as one interval, which is the closed-interval union.",
        "walkthrough": "intervals = [[1, 3], [8, 10], [2, 6], [9, 11], [15, 18]]. After sort: [1, 3], [2, 6], [8, 10], [9, 11], [15, 18].\nSeed [1, 3]. [2, 6] overlaps, extend to [1, 6]. [8, 10] starts after 6, append. [9, 11] overlaps, extend to [8, 11]. [15, 18] appends.\nResult [[1, 6], [8, 11], [15, 18]].",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "A single interval: return it unchanged.",
            "One interval containing all others: result is that one span.",
            "Touching endpoints [1, 4] and [4, 5] merge to [1, 5].",
            "Already disjoint and sorted: each interval is appended as-is.",
        ],
        "mistakes": [
            "Sorting by end instead of start, which can miss a late-starting interval that still overlaps.",
            "Using start < last_end so touching intervals stay split.",
            "Extending with the new end only, forgetting max with the old end when the new interval is nested.",
            "Mutating intervals[0] in place so the caller's list changes.",
        ],
        "takeaway": "Merge intervals: sort by start, then only the running tail can absorb the next interval.",
    },
    158: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result: List[List[int]] = []
        start, end = newInterval
        i = 0
        n = len(intervals)
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        result.append([start, end])
        while i < n:
            result.append(intervals[i])
            i += 1
        return result
""",
        "plain": "You already have a sorted list of disjoint closed intervals. Insert one more interval and return the list still sorted and merged, so any overlap with the newcomer is absorbed.",
        "pattern": "Three-way scan of an already-sorted list: copy intervals that end before the new start, merge everything that overlaps the newcomer, then copy the rest. No extra sort is needed.",
        "brute": "Append newInterval onto the list and run the full merge-intervals algorithm. Correct, but you re-sort n+1 already-ordered intervals.",
        "brute_complexity": ("O(n log n)", "O(n)"),
        "optimal": "Walk left to right. While the current interval ends strictly before the new start, it cannot overlap: copy it. Then while the current interval starts at or before the new end, expand [start, end] to the running union. Append that union, then copy the remaining intervals which all start after the union.",
        "why": "Because the input is sorted and disjoint, the overlapping region is a contiguous slice. Everything left of that slice is unchanged, everything right is unchanged, and the slice plus newInterval collapses to one interval. The two while-conditions (end < newStart, start <= newEnd) are the closed-interval overlap tests against the expanding newcomer.",
        "walkthrough": "intervals = [[1, 2], [3, 5], [8, 10], [12, 16]], newInterval = [4, 9].\n[1, 2] ends at 2 < 4: copy.\n[3, 5] starts 3 <= 9: union becomes [3, 9].\n[8, 10] starts 8 <= 9: union becomes [3, 10].\n[12, 16] starts 12 > 10: stop merging.\nAppend [3, 10], then copy [12, 16].\nResult [[1, 2], [3, 10], [12, 16]].",
        "complexity": ("O(n)", "O(n)"),
        "edges": [
            "Empty intervals: the result is just [newInterval].",
            "newInterval sits entirely before the first, or entirely after the last: prepend/append with no merge.",
            "newInterval swallows every existing interval: one row remains.",
            "newInterval nested inside one interval: that interval is unchanged (union equals it).",
            "Touching endpoints merge because start <= end uses closed intervals.",
        ],
        "mistakes": [
            "Sorting again, throwing away the O(n) opportunity.",
            "Comparing with the original newInterval after already expanding start/end, so later overlaps are missed.",
            "Using strict < on both sides and leaving touching intervals split.",
            "Forgetting to append the merged interval when the overlap loop never runs (insert into a gap).",
        ],
        "takeaway": "Insert interval is a linear three-phase scan: copy before, union the overlap slice, copy after.",
    },
    159: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda iv: iv[1])
        removed = 0
        prev_end = float("-inf")
        for start, end in intervals:
            if start < prev_end:
                removed += 1
            else:
                prev_end = end
        return removed
""",
        "plain": "Delete the fewest closed intervals so that the rest do not overlap. Touching endpoints (one ends where the next starts) do not count as overlap. Return the deletion count, not the kept intervals.",
        "pattern": "Classic interval scheduling: sort by end time and keep an interval when it starts at or after the last kept end. Every skipped interval is a deletion. Keeping the earliest-finishing compatible interval leaves the most room for later ones.",
        "brute": "Try every subset, check pairwise disjointness, maximize kept size, return n minus that. Exponential.",
        "brute_complexity": ("O(2^n * n^2)", "O(n)"),
        "optimal": "Sort by end. prev_end starts at -inf. For each interval, if start < prev_end it overlaps the last kept interval: count a removal (throw this one away, keep the earlier-ending one already chosen). Otherwise keep it and set prev_end = end. The removal count is the answer.",
        "why": "Among overlapping candidates, the one that finishes first can never be a worse choice: any later interval that would fit after a longer one also fits after a shorter one. Sorting by end plus a single scan implements that greedy choice. Overlap uses start < prev_end so a start equal to the previous end is compatible.",
        "walkthrough": "intervals = [[1, 3], [2, 4], [3, 5], [6, 8]]. Sort by end is already that order.\nKeep [1, 3], prev_end = 3.\n[2, 4] has 2 < 3: remove (removed = 1).\n[3, 5] has 3 == 3: keep, prev_end = 5.\n[6, 8] keep.\nOne removal. Kept [1, 3], [3, 5], [6, 8].",
        "complexity": ("O(n log n)", "O(1)"),
        "edges": [
            "Already disjoint: removed = 0.",
            "All intervals share a common point: keep the one that ends first, remove the rest.",
            "Touching [1, 2] and [2, 3]: start == prev_end, keep both.",
            "Identical intervals: each later copy overlaps, so n-1 removals.",
        ],
        "mistakes": [
            "Sorting by start instead of end; a long early interval then blocks many short later ones.",
            "Using start <= prev_end, which treats touching intervals as overlapping and over-deletes.",
            "Returning the number kept instead of the number removed.",
            "Updating prev_end even when you remove, which replaces a short interval with a longer overlapping one.",
        ],
        "takeaway": "Non-overlapping deletions: sort by end, keep if start >= last kept end, count the rest as removals.",
    },
    160: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class MyCalendar:
    def __init__(self):
        self.booked: List[List[int]] = []

    def book(self, start: int, end: int) -> bool:
        for booked_start, booked_end in self.booked:
            if start < booked_end and booked_start < end:
                return False
        self.booked.append([start, end])
        return True
""",
        "plain": "A calendar stores half-open bookings [start, end). book(start, end) succeeds and records the range only when it does not overlap any existing booking. Touching is allowed: a meeting that ends at 10 and one that starts at 10 can both exist. Return True on a successful insert, False otherwise (and do not insert).",
        "pattern": "Maintain the accepted intervals and reject a candidate when the open-interval overlap test start < other_end and other_start < end holds against any of them. Linear scan is enough for the usual interview constraints; a sorted list plus binary search is the same idea with faster queries.",
        "brute": "The linear scan is already the straightforward approach. A slower variant would rebuild a timeline array if the time domain were tiny, which it is not.",
        "brute_complexity": ("O(n) per book", "O(n)"),
        "optimal": "Store accepted [start, end) pairs in a list. On book, loop: if the new range overlaps any stored range, return False without appending. Otherwise append and return True. Overlap for half-open intervals is start < booked_end and booked_start < end.",
        "why": "Two half-open ranges overlap iff each starts before the other ends. Equality of start with the other's end is a touch, not an overlap, which matches the calendar rule. Rejecting before append keeps the stored set equal to the successfully booked set, so later checks stay sound.",
        "walkthrough": "book(10, 20) -> empty, store [10, 20], True.\nbook(15, 25) -> 15 < 20 and 10 < 25, overlap, False, storage unchanged.\nbook(20, 30) -> 20 < 20 is false, so no overlap, store [10, 20] and [20, 30], True.\nbook(18, 20) -> 18 < 20 and 10 < 20, overlap with the first, False.",
        "complexity": ("O(n) per book", "O(n)"),
        "edges": [
            "First booking always succeeds.",
            "Touching at an endpoint succeeds.",
            "A new interval nested inside an existing one fails.",
            "A new interval that strictly contains an existing one also fails.",
            "Repeated identical booking: second call overlaps and returns False.",
        ],
        "mistakes": [
            "Using <= in the overlap test, which rejects legal back-to-back meetings.",
            "Appending before the overlap check, so a rejected booking still blocks later ones.",
            "Treating the ranges as closed [start, end] and then being surprised that end==next start is an overlap.",
            "Assuming bookings arrive in order; they do not, so you cannot only compare against the last insert.",
        ],
        "takeaway": "MyCalendar stores accepted half-open ranges and rejects any candidate that starts before another ends and vice versa.",
        "alternatives": "Keep booked sorted by start and bisect for the insertion point; check only the neighbor on the left and the neighbor on the right. Same overlap rule, O(n) insert because of list shift, O(log n) to find the neighbors. A balanced tree of intervals is the data-structure follow-up.",
    },
    161: {
        "imports": "import heapq\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def minGroups(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        ends: List[int] = []
        for start, end in intervals:
            if ends and ends[0] < start:
                heapq.heappop(ends)
            heapq.heappush(ends, end)
        return len(ends)
""",
        "plain": "Split closed intervals into as few groups as possible so that intervals inside one group do not overlap. Intervals that share an endpoint overlap and cannot share a group. Return the size of that partition (the number of groups), not the groups themselves.",
        "pattern": "This is 'minimum number of concurrent rooms' / greedy coloring of interval graphs. Sort by start. A min-heap of group end times tells you the earliest a group frees. If the earliest end is strictly before the next start, reuse that group; otherwise open a new one. The heap size at the end is the number of groups.",
        "brute": "Assign each interval to the first compatible group, scanning all groups each time. Correct but O(n^2), and group order needs care.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "Sort intervals by start (end as a tie-break is automatic with a two-field sort). Heap holds the end time of each live group. For an interval, if heap[0] < start the earliest group is free: pop it. Always push this interval's end. Return len(heap). The comparison is strict because closed intervals that meet at an endpoint still collide.",
        "why": "The minimum groups equals the maximum number of intervals covering any single point. The heap simulation never uses more groups than that peak: a new group is opened only when every existing group is still occupied, which is exactly when the new start lies under that peak. Reusing the earliest-finishing group is safe because any later-finishing group would only be busier.",
        "walkthrough": "intervals = [[1, 5], [2, 3], [5, 7]]. Sort is already that order.\n[1, 5]: heap [5], one group.\n[2, 3]: 5 < 2 is false, push 3, heap [3, 5], two groups.\n[5, 7]: 3 < 5, pop 3, push 7, heap [5, 7], still two groups.\nAnswer 2. [1, 5] and [5, 7] share time 5, so they needed distinct groups; [2, 3] reused nothing but later freed a slot that [5, 7] could not take from [1, 5].",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "All intervals disjoint: one group, the heap pops before every push after the first.",
            "All intervals share a point: n groups.",
            "Two intervals touching at an endpoint: two groups (closed intervals).",
            "A chain of nested intervals: depth equals the heap's peak size.",
        ],
        "mistakes": [
            "Using heap[0] <= start, which would reuse a group that still occupies the shared endpoint.",
            "Sorting by end instead of start, so a late-starting short interval is processed too late to reuse.",
            "Popping without pushing when a group frees, which drops a group from the pool instead of reusing it.",
            "Sweep-line events that process a start before an end at the same time without using end+1, so a closed-interval touch is missed or double-counted.",
        ],
        "takeaway": "Minimum interval groups = max concurrency: sort by start, reuse the group with the earliest end when that end is strictly before the next start.",
        "alternatives": "Sweep line: emit (start, +1) and (end+1, -1) because intervals are closed, sort events by time then by delta so a leave at t is processed before a join at t, and track the running sum's maximum. Same O(n log n).",
    },
    162: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda balloon: balloon[1])
        arrows = 0
        limit = float("-inf")
        for start, end in points:
            if start > limit:
                arrows += 1
                limit = end
        return arrows
""",
        "plain": "Balloons occupy closed segments on a number line. One arrow at position x bursts every balloon whose segment contains x. Return the fewest arrows that burst all balloons. Balloons that only touch at an endpoint still share that point, so one arrow there bursts both.",
        "pattern": "Greedy hit of the earliest-ending balloon: sort by end, shoot at that end, and skip every later balloon whose start is still <= that shot. A new arrow is needed only when a balloon starts strictly after the current shot.",
        "brute": "Try every subset of shot positions taken from the 2n endpoints, check coverage. Intractable.",
        "brute_complexity": ("O(2^{2n} * n)", "O(n)"),
        "optimal": "Sort balloons by end. limit is the position of the last arrow, initially -inf. For each balloon, if start > limit it missed the last shot: fire a new arrow at this balloon's end and set limit = end. Otherwise the current arrow already pierces it. The arrow count is the answer.",
        "why": "The balloon that finishes first must be hit somewhere in its range. Shooting at its end point also hits every balloon that overlaps it and extends further right; shooting earlier cannot hit more of those later balloons. When a balloon starts after that end, it is disjoint from every previously shot balloon's forced point, so a new arrow is required. Touching uses start > limit, not >=, because the shared endpoint is a legal shared shot.",
        "walkthrough": "points = [[1, 6], [2, 8], [7, 12], [10, 16]]. Sort by end: [1, 6], [2, 8], [7, 12], [10, 16].\n[1, 6]: 1 > -inf, arrow 1 at 6.\n[2, 8]: 2 <= 6, already burst.\n[7, 12]: 7 > 6, arrow 2 at 12.\n[10, 16]: 10 <= 12, already burst.\nTwo arrows. Contrast with non-overlapping removals: there a touch was compatible; here a touch is a shared hit.",
        "complexity": ("O(n log n)", "O(1)"),
        "edges": [
            "One balloon: one arrow.",
            "All balloons share a common point: one arrow.",
            "Pairwise touching [1, 2], [2, 3], [3, 4]: one arrow is not enough for a chain of touches that do not share a single x, but each adjacent pair shares a point. Greedy: shoot at 2, bursts first two; [3, 4] starts at 3 > 2, second arrow. Two arrows.",
            "Negative coordinates; sorting by end still works.",
        ],
        "mistakes": [
            "Copying the eraseOverlapIntervals comparison (start < limit) so a touching balloon is treated as already burst when the shot was at a strictly earlier end.",
            "Sorting by start: a long balloon processed first can place a shot too far left.",
            "Counting balloons instead of shots, or returning the number of skipped balloons.",
            "Using a strict end sort but updating limit to min(limit, end) on a skip; the shot position is already fixed.",
        ],
        "takeaway": "Min arrows: sort by end, shoot at that end, and only fire again when a balloon starts strictly after the last shot.",
    },
    163: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0
        for i, jump in enumerate(nums):
            if i > farthest:
                return False
            farthest = max(farthest, i + jump)
            if farthest >= len(nums) - 1:
                return True
        return True
""",
        "plain": "You stand at index 0 of an array. From i you may jump to any index in (i, i+nums[i]]. Decide whether you can reach the last index. Landing exactly on the last index counts; overshooting past it also counts as success.",
        "pattern": "Greedy farthest-reach. The reachable prefix is [0, farthest]. When you visit i inside that prefix you may extend farthest to i+nums[i]. If some i is beyond farthest, a gap has opened and the end is impossible.",
        "brute": "DFS/BFS from 0, trying every legal jump. Memoizing 'can reach from i' is O(n^2) in the worst case when nums[i] is large.",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "farthest starts at 0. For each index i, if i > farthest return False (you cannot even stand here). Else farthest = max(farthest, i + nums[i]). If farthest reaches or passes n-1, return True. If the loop finishes, you stood on every index, including the last.",
        "why": "Reachability from 0 is a single growing interval: if i is reachable then every j in [i, i+nums[i]] is reachable, so the union of those intervals is [0, max_i (i+nums[i])] over reachable i. Tracking only that max is enough. A gap appears iff some index is visited with i > farthest; then every later index is also cut off.",
        "walkthrough": "nums = [2, 3, 1, 1, 4]. i=0, farthest = 2. i=1, farthest = max(2, 4) = 4 which is the last index, True.\nnums = [3, 2, 1, 0, 4]. i=0 farthest=3; i=1,2,3 stay at 3; i=3 is still reachable but adds 0; i=4 > 3, False. The 0 opened a gap before the 4.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Single element: already at the end, True even if nums[0] is 0.",
            "nums[0] = 0 and n > 1: False immediately on i = 1.",
            "A 0 in the middle that is still bypassed by an earlier long jump: True.",
            "Last value is 0: irrelevant, you only need to reach that index, not jump from it.",
        ],
        "mistakes": [
            "Stopping at i == farthest without extending, missing a jump that starts exactly at the old frontier.",
            "Requiring an exact landing on n-1 rather than farthest >= n-1.",
            "Jumping only the full nums[i] instead of any distance up to it; the farthest greedy already covers the 'any distance' rule.",
            "O(n^2) nested loops that TLE on large jump lengths.",
        ],
        "takeaway": "Jump Game is a running farthest index; a gap (i > farthest) means the end is unreachable.",
    },
    164: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        end = 0
        farthest = 0
        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            if i == end:
                jumps += 1
                end = farthest
        return jumps
""",
        "plain": "Same jump rules as Jump Game, but now you must return the minimum number of jumps to reach the last index. The last index is always reachable, so you do not need a failure path.",
        "pattern": "Greedy BFS on the array: each jump is a level. end is the right edge of the current level (indices reachable with the jumps used so far). farthest is the farthest index you can see while scanning that level. When i hits end, you are forced to take one more jump and the new level ends at farthest.",
        "brute": "DP: min_jumps[i] = 1 + min of min_jumps[j] over j that can reach i. O(n^2).",
        "brute_complexity": ("O(n^2)", "O(n)"),
        "optimal": "jumps = 0, end = 0, farthest = 0. Scan i from 0 to n-2 (you never jump from the last index). Update farthest with i+nums[i]. When i equals end, increment jumps and set end = farthest. After the scan, jumps is the shortest path length.",
        "why": "All indices in (previous_end, end] are reachable in the same number of jumps. The best next jump is the one that maximizes the reach among those indices; that maximum is farthest. Closing a level at end and opening the next at farthest is exactly BFS without a queue. Stopping at n-2 avoids counting a phantom jump after you have already reached the end.",
        "walkthrough": "nums = [2, 3, 1, 1, 4], n-1 = 4.\ni=0: farthest = 2, i == end 0, jumps = 1, end = 2. First jump covers up to index 2.\ni=1: farthest = max(2, 4) = 4.\ni=2: farthest = 4, i == end 2, jumps = 2, end = 4.\ni=3: farthest stays 4, i != end.\nLoop ends. Two jumps: 0 -> 1 -> 4.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Length 1: loop does not run, jumps stays 0.",
            "Every nums[i] = 1: jumps = n-1, each level is a single index.",
            "nums[0] already reaches the end: one jump, end becomes farthest on i=0.",
            "A later 0 that is still inside a previous farthest: you never stand on it as a required launch point.",
        ],
        "mistakes": [
            "Iterating through the last index, which adds an extra jump when end lands on n-1.",
            "Resetting farthest to 0 at each level instead of carrying the max already computed.",
            "Returning farthest or end instead of jumps.",
            "Mixing this with canJump's early False; here the end is guaranteed reachable.",
        ],
        "takeaway": "Jump Game II is BFS levels on an array: when i hits the current end, take one jump and extend end to the farthest seen.",
    },
    165: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas) < sum(cost):
            return -1
        tank = 0
        start = 0
        for i in range(len(gas)):
            tank += gas[i] - cost[i]
            if tank < 0:
                start = i + 1
                tank = 0
        return start
""",
        "plain": "Stations sit on a circle. Station i gives gas[i] and the drive to i+1 costs cost[i]. Start with an empty tank at some station and complete one full loop without going negative. Return a valid starting index, or -1 if none exists. If a solution exists it is unique.",
        "pattern": "First check total gas versus total cost; if the net is negative, no start works. Otherwise a single scan finds the unique start: whenever the running tank dips below 0, every start inside the failed prefix is impossible, so reset the candidate to i+1 and the tank to 0.",
        "brute": "For each start, simulate a full circle. O(n^2).",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "If sum(gas) < sum(cost) return -1. tank = 0, start = 0. For i in 0..n-1: tank += gas[i]-cost[i]; if tank < 0, set start = i+1 and tank = 0. After the loop, because the total is non-negative, start is a valid unique answer (it will be < n).",
        "why": "If a prefix starting at s goes negative at i, then every start in [s, i] also fails: each of those starts has even less leftover when it reaches i. So s jumps to i+1. The leftover after a full pass of the remaining suffix plus the skipped prefix is the global surplus, which is non-negative by the total check, so the suffix start can finish the circle. Uniqueness follows from the same cut: two valid starts would imply a failed dip that contradicts both being valid.",
        "walkthrough": "gas = [1, 2, 3, 4, 5], cost = [3, 4, 5, 1, 2]. Diffs: -2, -2, -2, +3, +3. Total 0, so a start exists.\ni=0 tank=-2 < 0, start=1, tank=0.\ni=1 tank=-2, start=2, tank=0.\ni=2 tank=-2, start=3, tank=0.\ni=3 tank=3; i=4 tank=6. Return 3.\nFrom 3: tank 4-1=3, then 5-2=6, then 1-3=4, 2-4=2, 3-5=0, never negative.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "n = 1: either gas[0] >= cost[0] and start 0, or -1.",
            "Total gas == total cost: a start exists; tank ends at 0 on a successful loop.",
            "Every prefix of diffs is negative until the last station: start is the last index.",
            "All diffs non-negative: start stays 0.",
        ],
        "mistakes": [
            "Skipping the total-sum check and returning start even when the whole circle is impossible (start would be n).",
            "Resetting start without resetting tank, so a leftover deficit poisons the next candidate.",
            "Using <= 0 and discarding a start that arrives empty at the next station, which is still legal.",
            "Simulating modulo indexing in the greedy scan; the reset proof already handles the wrap.",
        ],
        "takeaway": "Gas station: if total gas is enough, the unique start is just after the lowest point of the running deficit.",
    },
    166: {
        "imports": "from collections import Counter\nfrom typing import List",
        "helpers": "",
        "code": """class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        count = Counter(hand)
        for start in sorted(count):
            need = count[start]
            if need == 0:
                continue
            for value in range(start, start + groupSize):
                if count[value] < need:
                    return False
                count[value] -= need
        return True
""",
        "plain": "You hold integers (card ranks). Split them into groups of length groupSize so that each group is consecutive ranks, like 3,4,5. Each card is used once. Return whether such a partition exists. groupSize = 1 is trivially True for any hand.",
        "pattern": "Greedy from the smallest remaining rank. If x leftover cards of rank r exist, they must each start a straight r, r+1, ..., r+groupSize-1, so you subtract that many from each of those ranks. A shortage anywhere fails.",
        "brute": "Backtracking: repeatedly pick a leftover card and try to build a straight from it. Exponential.",
        "brute_complexity": ("O(n!)", "O(n)"),
        "optimal": "If n is not divisible by groupSize, False. Count ranks. Walk ranks in sorted order. When rank r still has need copies, those copies must head straights starting at r (anything smaller is already consumed). Subtract need from r, r+1, ..., r+groupSize-1; if some rank has fewer than need left, return False. If the map drains cleanly, True.",
        "why": "The smallest remaining rank has no leftover card that could sit in the middle of a later straight: every leftover copy must be the left endpoint of a group. That forces the next groupSize-1 ranks to supply the same multiplicity. Doing this from left to right never needs to backtrack on interval graphs of this form (consecutive-ones).",
        "walkthrough": "hand = [1, 2, 3, 6, 2, 3, 4, 7, 8], groupSize = 3. Counts: 1:1, 2:2, 3:2, 4:1, 6:1, 7:1, 8:1.\nStart 1, need 1: take 1,2,3. Left: 2:1, 3:1, 4:1, 6:1, 7:1, 8:1.\nStart 2, need 1: take 2,3,4.\nStart 6, need 1: take 6,7,8.\nEmpty, True. If 8 were missing, the last subtraction would find count[8] < 1 and fail.",
        "complexity": ("O(n log n)", "O(n)"),
        "edges": [
            "groupSize = 1: every card is its own group, always True.",
            "len(hand) not divisible by groupSize: immediate False.",
            "A gap in the middle of a would-be straight: False.",
            "Extra copies of a middle rank that cannot head a new straight from a smaller start: they become a later start and must themselves extend.",
            "Duplicate-heavy hand like three identical ranks and groupSize 2: False (cannot make consecutives).",
        ],
        "mistakes": [
            "Always starting a group at min(hand) once, instead of repeating while that min still has leftover copies.",
            "Subtracting 1 per pass instead of need, which still works but hides the 'all leftover copies of the min must start a group' invariant.",
            "Sorting the whole hand and then using a sliding window without a count, which breaks when duplicates skip.",
            "Allowing wrap-around ranks; ranks are linear, not modular.",
        ],
        "takeaway": "Hand of straights: count, then from the smallest leftover rank peel off that many consecutive groups of length groupSize.",
    },
    167: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last = {ch: i for i, ch in enumerate(s)}
        result: List[int] = []
        start = 0
        end = 0
        for i, ch in enumerate(s):
            end = max(end, last[ch])
            if i == end:
                result.append(end - start + 1)
                start = i + 1
        return result
""",
        "plain": "Split a string into as many contiguous pieces as possible so that each letter appears in at most one piece. Return the lengths of those pieces in order. Pieces cannot be empty, and every character of s belongs to exactly one piece.",
        "pattern": "Greedy interval covering keyed by each character's last index. As you scan, the current piece must extend to the last occurrence of every character seen so far. When the scan index catches that running end, the piece is closed.",
        "brute": "Try every cut position and check that the left piece's alphabet is disjoint from the right remainder, recurse. Exponential.",
        "brute_complexity": ("O(2^n * n)", "O(n)"),
        "optimal": "Record last[ch] = rightmost index of ch. start = 0, end = 0. For i, ch in s: end = max(end, last[ch]). If i == end, append (end - start + 1) and set start = i + 1. The list of lengths is the partition.",
        "why": "A piece that contains a character c must contain every occurrence of c, hence must reach last[c]. Extending end to the max last[] among characters already inside the piece is the smallest legal close point. Closing earlier would split some character; waiting longer would merge two independent pieces and violate 'as many pieces as possible'. When i hits end, no unfinished character remains in the piece.",
        "walkthrough": "s = 'abcabxyyzz'. last: a=3, b=4, c=2, x=5, y=7, z=9.\ni=0 a, end=3; i=1 b, end=4; i=2 c, end=4; i=3 a, end=4; i=4 b, end=4 = i, piece length 5, start=5.\ni=5 x, end=5 = i, piece length 1, start=6.\ni=6 y, end=7; i=7 y, end=7 = i, piece length 2, start=8.\ni=8 z, end=9; i=9 z, piece length 2.\nLengths [5, 1, 2, 2]. Letters {a,b,c}, {x}, {y}, {z} are disjoint.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "All unique letters: n pieces of length 1.",
            "One letter repeated: one piece of length n.",
            "A letter whose last index is the end of the string: it glues everything from its first occurrence to the end into one piece.",
            "Two letters interleaved (abab): one piece covering the whole span.",
        ],
        "mistakes": [
            "Using the first index instead of the last, which closes too early and splits a letter.",
            "Appending i - start without +1 (off-by-one length).",
            "Resetting end to 0 instead of to the next character's last, or forgetting to move start.",
            "Trying to mutate the string or build the pieces themselves; only lengths are required.",
        ],
        "takeaway": "Partition labels: stretch the current piece to the farthest last-index of its letters, and cut when the scan catches that far end.",
    },
    168: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        got_x = got_y = got_z = False
        tx, ty, tz = target
        for x, y, z in triplets:
            if x > tx or y > ty or z > tz:
                continue
            if x == tx:
                got_x = True
            if y == ty:
                got_y = True
            if z == tz:
                got_z = True
        return got_x and got_y and got_z
""",
        "plain": "A merge of two triplets replaces them with the element-wise max. You may merge any number of times. Decide whether some subset of the given triplets can merge into exactly the target triplet — not larger in any coordinate, not smaller.",
        "pattern": "Greedy filter then OR-collect. Any triplet that exceeds target in even one coordinate is poison: a max with it can never get back under target. Among the rest, you only need to know whether each target coordinate appears as an equal in at least one surviving triplet.",
        "brute": "Enumerate subsets, fold with element-wise max, compare to target. Exponential.",
        "brute_complexity": ("O(2^n)", "O(n)"),
        "optimal": "Skip every triplet with x > target[0] or y > target[1] or z > target[2]. On a surviving triplet, if x equals target[0] mark the x-slot, similarly for y and z. Return whether all three slots were marked. You do not need to actually merge.",
        "why": "Element-wise max is monotonic: once a coordinate is too big it stays too big, so poison triplets are never usable. Among safe triplets, max can only increase a coordinate toward target, never past it. Reaching exactly target[i] therefore requires at least one safe triplet that already equals target[i] in that slot; the other slots of that triplet are <= target and cannot hurt. Collecting the three equalities independently is equivalent to merging those witnesses.",
        "walkthrough": "target = [3, 5, 7], triplets = [[2, 5, 3], [3, 4, 7], [4, 5, 7], [3, 5, 1]].\n[4, 5, 7] has 4 > 3: skip (would lock x at least 4).\n[2, 5, 3]: safe, marks y (5==5).\n[3, 4, 7]: safe, marks x and z.\n[3, 5, 1]: safe, marks x and y.\nAll three flags true. The witnesses [3, 4, 7] and [2, 5, 3] max to [3, 5, 7].",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "target itself sits in the list: True immediately after that one triplet marks all three.",
            "Every triplet exceeds in some coordinate: all skipped, False.",
            "Safe triplets cover x and y but never z: False.",
            "A triplet matching two coordinates but exceeding the third: skipped entirely, cannot donate those two matches.",
        ],
        "mistakes": [
            "Taking max across all triplets including poison ones, then comparing to target.",
            "Requiring a single triplet to match the whole target instead of combining coordinates.",
            "Using OR on the raw values (x | y | z) instead of tracking per-coordinate equality flags.",
            "Allowing a coordinate strictly less than target to 'count' without some other triplet filling the gap.",
        ],
        "takeaway": "Merge triplets: drop any row that overshoots target, then check that each target coordinate appears in some surviving row.",
    },
    169: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = current = nums[0]
        for value in nums[1:]:
            current = max(value, current + value)
            best = max(best, current)
        return best
""",
        "plain": "Return the maximum sum of any non-empty contiguous slice of the array. The slice can be a single element. Negatives are allowed, so the answer may itself be negative (the largest element) when every slice that adds a neighbor is worse.",
        "pattern": "Kadane: at each index decide whether to extend the previous best-ending-here slice or to start a new slice at this index. Track the global max of those ending-here values.",
        "brute": "For every pair L, R compute the sum of nums[L..R]. O(n^2) with prefix sums, O(n^3) without.",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "best = current = nums[0]. For each later value: current = max(value, current + value) — start fresh if the prefix ending at the previous index was negative baggage. Then best = max(best, current). Return best.",
        "why": "Any maximum slice either includes the previous index or starts here. If the best slice ending at i-1 has a negative sum, appending it to nums[i] cannot beat starting over at i. So the best ending at i is a local two-way choice, and the global answer is the max of those. The invariant current = best sum of a slice that ends at the current index is maintained in O(1).",
        "walkthrough": "nums = [3, -4, 5, -2, 1, 3, -6, 2].\n3: current=3, best=3.\n-4: max(-4, 3-4)=-1, best=3.\n5: max(5, -1+5)=5, best=5.\n-2: max(-2, 5-2)=3, best=5.\n1: max(1, 3+1)=4, best=5.\n3: max(3, 4+3)=7, best=7.\n-6: max(-6, 7-6)=1, best=7.\n2: max(2, 1+2)=3, best=7.\nAnswer 7 from [5, -2, 1, 3]. Kadane dropped the leading 3,-4 because that prefix was a net -1.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "All negative: answer is the largest (least negative) single element; current restarts at every index.",
            "All positive: answer is the whole array; current never restarts.",
            "Single element: return it.",
            "A zero: starting at 0 is only useful if everything around is negative; Kadane still handles it.",
        ],
        "mistakes": [
            "Initializing best to 0, which fails on an all-negative array.",
            "Using min instead of max when choosing to restart, or writing current += value without the restart option.",
            "Allowing an empty subarray (sum 0) when the problem requires non-empty.",
            "Resetting current to 0 after a negative instead of to the current value, which drops a lone large negative that might be the answer.",
        ],
        "takeaway": "Kadane: the best slice ending here is either this element alone or this element glued to the best slice that ended just before.",
        "alternatives": "Divide and conquer (max of left half, right half, and the best crossing suffix+prefix) is O(n log n) and is the usual follow-up. Prefix sums plus a running minimum prefix is the same O(n) idea in extra space.",
    },
    170: {
        "imports": "from typing import List",
        "helpers": "",
        "code": """class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        best = max_ending = min_ending = nums[0]
        for value in nums[1:]:
            candidates = (value, max_ending * value, min_ending * value)
            max_ending = max(candidates)
            min_ending = min(candidates)
            best = max(best, max_ending)
        return best
""",
        "plain": "Return the maximum product of any non-empty contiguous slice. Negatives and zeros appear, so a slice that looks bad (very negative) can become the winner after one more negative, and a zero kills every product that includes it.",
        "pattern": "Kadane for products, but you must track both the maximum and the minimum product ending at the current index. The min is kept because a later negative will flip it into a candidate maximum. Snapshot both old values before updating, or a sequential overwrite uses the new max to compute the min.",
        "brute": "For every L, R multiply nums[L..R]. Zeros and negatives fall out naturally. O(n^2).",
        "brute_complexity": ("O(n^2)", "O(1)"),
        "optimal": "best = max_ending = min_ending = nums[0]. For each later value, form the triple (value, max_ending*value, min_ending*value). The new max_ending is the max of that triple; the new min_ending is the min. Then best = max(best, max_ending). Starting a slice at value handles zeros (the products become 0, and value itself may restart) and sign flips.",
        "why": "The best product ending at i is one of three things: nums[i] alone, (best product ending at i-1)*nums[i], or (worst product ending at i-1)*nums[i]. The third option exists because if nums[i] is negative, the worst (most negative) prefix product becomes the best. If nums[i] is zero, both products collapse to 0 and the next index starts fresh. The global answer is the max of the ending-here maxima, including the first element so a length-1 array is covered.",
        "walkthrough": "nums = [2, -5, 3, -1].\nStart max=2, min=2, best=2.\n-5: candidates (-5, 2*-5=-10, 2*-5=-10) -> max=-5, min=-10, best=2.\n3: candidates (3, -5*3=-15, -10*3=-30) -> max=3, min=-30, best=3. The slice [3] restarts after the negative.\n-1: candidates (-1, 3*-1=-3, -30*-1=30) -> max=30, min=-3, best=30.\nThe min -30 was the whole prefix 2*-5*3; multiplying by the closing -1 flipped it into 30, the full array. That is why the min must ride along.",
        "complexity": ("O(n)", "O(1)"),
        "edges": [
            "Single element, including 0 or a negative: return that element.",
            "A zero in the middle: products on either side are independent; max_ending and min_ending both become 0 at the zero, then restart.",
            "Two negatives wrapping positives: the min-product path is what captures the sign flip.",
            "Odd count of negatives: the max product may exclude one negative (the algorithm does this by restarting at a local value).",
            "All zeros: answer 0.",
        ],
        "mistakes": [
            "Tracking only the max product, which misses the sign-flip from a stored negative min.",
            "Updating max_ending first and then using that new value when computing min_ending; both must come from the previous step (the candidates tuple avoids this).",
            "Initializing best to 0, failing when the array is all negative and has odd length.",
            "Using addition Kadane instead of multiplication, or resetting on negative as if negatives were always harmful.",
        ],
        "takeaway": "Max product subarray keeps both the min and max product ending here, because a negative turns the min into the next max.",
        "alternatives": "Split the array on zeros and, for each zero-free piece, compare the full product, the product after dropping the prefix through the first negative, and the product after dropping the suffix through the last negative. Same O(n), more casework.",
    },
}
