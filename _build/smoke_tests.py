"""Behavioral smoke tests for flagged reference solutions."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(rel: str):
    path = ROOT / rel
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def eq(actual, expected, label: str) -> None:
    if actual != expected:
        raise AssertionError(f"{label}: {actual!r} != {expected!r}")


def main() -> None:
    m = load("solutions/arrays-hashing/001-two-sum/reference_solution.py")
    eq(m.Solution().twoSum([2, 7, 11, 15], 9), [0, 1], "001")

    m = load("solutions/arrays-hashing/002-contains-duplicate/reference_solution.py")
    eq(m.Solution().containsDuplicate([1, 2, 3, 1]), True, "002")

    m = load("solutions/arrays-hashing/005-top-k-frequent-elements/reference_solution.py")
    got = sorted(m.Solution().topKFrequent([1, 1, 1, 2, 2, 3], 2))
    eq(got, [1, 2], "005")

    m = load("solutions/arrays-hashing/030-sort-colors/reference_solution.py")
    arr = [2, 0, 2, 1, 1, 0]
    m.Solution().sortColors(arr)
    eq(arr, [0, 0, 1, 1, 2, 2], "030")

    m = load("solutions/two-pointers/031-valid-palindrome/reference_solution.py")
    eq(m.Solution().isPalindrome("A man, a plan, a canal: Panama"), True, "031")
    eq(m.Solution().isPalindrome("race a car"), False, "031b")

    m = load("solutions/two-pointers/035-trapping-rain-water/reference_solution.py")
    eq(m.Solution().trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6, "035")

    m = load("solutions/sliding-window/050-minimum-window-substring/reference_solution.py")
    eq(m.Solution().minWindow("ADOBECODEBANC", "ABC"), "BANC", "050")
    eq(m.Solution().minWindow("a", "aa"), "", "050b")

    m = load("solutions/sliding-window/060-longest-subarray-of-1s-after-deleting-one-element/reference_solution.py")
    eq(m.Solution().longestSubarray([1, 1, 0, 1]), 3, "060")
    eq(m.Solution().longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]), 5, "060b")
    eq(m.Solution().longestSubarray([1, 1, 1]), 2, "060c")

    m = load("solutions/stack-monotonic/061-valid-parentheses/reference_solution.py")
    eq(m.Solution().isValid("()[]{}"), True, "061")
    eq(m.Solution().isValid("(]"), False, "061b")

    m = load("solutions/stack-monotonic/067-largest-rectangle-in-histogram/reference_solution.py")
    eq(m.Solution().largestRectangleArea([2, 1, 5, 6, 2, 3]), 10, "067")
    eq(m.Solution().largestRectangleArea([2, 4]), 4, "067b")
    eq(m.Solution().largestRectangleArea([1]), 1, "067c")

    m = load("solutions/stack-monotonic/080-exclusive-time-of-functions/reference_solution.py")
    eq(
        m.Solution().exclusiveTime(2, ["0:start:0", "1:start:2", "1:end:5", "0:end:6"]),
        [3, 4],
        "080",
    )

    m = load("solutions/binary-search/081-binary-search/reference_solution.py")
    eq(m.Solution().search([-1, 0, 3, 5, 9, 12], 9), 4, "081")
    eq(m.Solution().search([-1, 0, 3, 5, 9, 12], 2), -1, "081b")

    m = load("solutions/binary-search/087-median-of-two-sorted-arrays/reference_solution.py")
    eq(m.Solution().findMedianSortedArrays([1, 3], [2]), 2.0, "087")
    eq(m.Solution().findMedianSortedArrays([1, 2], [3, 4]), 2.5, "087b")
    eq(m.Solution().findMedianSortedArrays([], [1]), 1.0, "087c")
    eq(m.Solution().findMedianSortedArrays([1], []), 1.0, "087d")
    eq(m.Solution().findMedianSortedArrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]), 5.5, "087e")

    # 100 uses guess(); skip runtime unless we inject it.

    m = load("solutions/linked-list/101-reverse-linked-list/reference_solution.py")
    n1, n2, n3 = m.ListNode(1), m.ListNode(2), m.ListNode(3)
    n1.next, n2.next = n2, n3
    head = m.Solution().reverseList(n1)
    eq([head.val, head.next.val, head.next.next.val], [3, 2, 1], "101")

    m = load("solutions/linked-list/109-lru-cache/reference_solution.py")
    cache = m.LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    eq(cache.get(1), 1, "109a")
    cache.put(3, 3)
    eq(cache.get(2), -1, "109b")
    cache.put(4, 4)
    eq(cache.get(1), -1, "109c")
    eq(cache.get(3), 3, "109d")
    eq(cache.get(4), 4, "109e")

    m = load("solutions/linked-list/115-reverse-nodes-in-k-group/reference_solution.py")

    def build(vals):
        dummy = m.ListNode(0)
        cur = dummy
        for v in vals:
            cur.next = m.ListNode(v)
            cur = cur.next
        return dummy.next

    def dump(node):
        out = []
        while node:
            out.append(node.val)
            node = node.next
        return out

    eq(dump(m.Solution().reverseKGroup(build([1, 2, 3, 4, 5]), 2)), [2, 1, 4, 3, 5], "115")
    eq(dump(m.Solution().reverseKGroup(build([1, 2, 3, 4, 5]), 3)), [3, 2, 1, 4, 5], "115b")

    m = load("solutions/linked-list/120-remove-duplicates-from-sorted-list-ii/reference_solution.py")
    eq(dump.__wrapped__ if False else dump(m.Solution().deleteDuplicates(build([1, 2, 3, 3, 4, 4, 5]))), [1, 2, 5], "120")

    m = load("solutions/trees-bst/121-invert-binary-tree/reference_solution.py")
    root = m.TreeNode(2, m.TreeNode(1), m.TreeNode(3))
    inv = m.Solution().invertTree(root)
    eq((inv.left.val, inv.right.val), (3, 1), "121")

    m = load("solutions/trees-bst/134-binary-tree-maximum-path-sum/reference_solution.py")
    t = m.TreeNode(1, m.TreeNode(2), m.TreeNode(3))
    eq(m.Solution().maxPathSum(t), 6, "134")
    t2 = m.TreeNode(-10, m.TreeNode(9), m.TreeNode(20, m.TreeNode(15), m.TreeNode(7)))
    eq(m.Solution().maxPathSum(t2), 42, "134b")

    m = load("solutions/trees-bst/135-serialize-and-deserialize-binary-tree/reference_solution.py")
    codec = m.Codec()
    tree = m.TreeNode(1, m.TreeNode(2), m.TreeNode(3, m.TreeNode(4), m.TreeNode(5)))
    again = codec.deserialize(codec.serialize(tree))
    eq(again.val, 1, "135a")
    eq(again.left.val, 2, "135b")
    eq(again.right.left.val, 4, "135c")
    eq(codec.deserialize(codec.serialize(None)), None, "135d")

    m = load("solutions/trees-bst/150-house-robber-iii/reference_solution.py")
    t = m.TreeNode(3, m.TreeNode(2, None, m.TreeNode(3)), m.TreeNode(3, None, m.TreeNode(1)))
    eq(m.Solution().rob(t), 7, "150")

    m = load("solutions/heap-intervals-greedy/151-kth-largest-element-in-an-array/reference_solution.py")
    eq(m.Solution().findKthLargest([3, 2, 1, 5, 6, 4], 2), 5, "151")

    m = load("solutions/heap-intervals-greedy/153-find-median-from-data-stream/reference_solution.py")
    mf = m.MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    eq(mf.findMedian(), 1.5, "153a")
    mf.addNum(3)
    eq(mf.findMedian(), 2.0, "153b")

    m = load("solutions/heap-intervals-greedy/170-maximum-product-subarray/reference_solution.py")
    eq(m.Solution().maxProduct([2, 3, -2, 4]), 6, "170")
    eq(m.Solution().maxProduct([-2, 0, -1]), 0, "170b")
    eq(m.Solution().maxProduct([-2]), -2, "170c")
    eq(m.Solution().maxProduct([-2, 3, -4]), 24, "170d")

    m = load("solutions/graphs/171-number-of-islands/reference_solution.py")
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    eq(m.Solution().numIslands(grid), 3, "171")

    m = load("solutions/graphs/178-course-schedule/reference_solution.py")
    eq(m.Solution().canFinish(2, [[1, 0]]), True, "178")
    eq(m.Solution().canFinish(2, [[1, 0], [0, 1]]), False, "178b")

    m = load("solutions/graphs/183-word-ladder/reference_solution.py")
    eq(
        m.Solution().ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]),
        5,
        "183",
    )
    eq(m.Solution().ladderLength("hit", "cog", ["hot", "dot", "dog", "lot", "log"]), 0, "183b")

    m = load("solutions/graphs/186-network-delay-time/reference_solution.py")
    eq(m.Solution().networkDelayTime([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2, "186")

    m = load("solutions/graphs/187-swim-in-rising-water/reference_solution.py")
    eq(m.Solution().swimInWater([[0, 2], [1, 3]]), 3, "187")

    m = load("solutions/graphs/203-critical-connections-in-a-network/reference_solution.py")
    bridges = m.Solution().criticalConnections(4, [[0, 1], [1, 2], [2, 0], [1, 3]])
    eq(sorted(sorted(x) for x in bridges), [[1, 3]], "203")

    m = load("solutions/graphs/204-shortest-path-visiting-all-nodes/reference_solution.py")
    eq(m.Solution().shortestPathLength([[1, 2, 3], [0], [0], [0]]), 4, "204")

    m = load("solutions/graphs/205-path-with-maximum-probability/reference_solution.py")
    got = m.Solution().maxProbability(3, [[0, 1], [1, 2], [0, 2]], [0.5, 0.5, 0.2], 0, 2)
    if abs(got - 0.25) > 1e-9:
        raise AssertionError(f"205: {got}")

    m = load("solutions/backtracking-tries/206-subsets/reference_solution.py")
    got = m.Solution().subsets([1, 2, 3])
    eq(sorted(tuple(x) for x in got), sorted(tuple(x) for x in [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]), "206")

    m = load("solutions/backtracking-tries/214-n-queens/reference_solution.py")
    boards = m.Solution().solveNQueens(4)
    eq(len(boards), 2, "214")

    m = load("solutions/backtracking-tries/221-implement-trie-prefix-tree/reference_solution.py")
    trie = m.Trie()
    trie.insert("apple")
    eq(trie.search("apple"), True, "221a")
    eq(trie.search("app"), False, "221b")
    eq(trie.startsWith("app"), True, "221c")

    m = load("solutions/backtracking-tries/223-word-search-ii/reference_solution.py")
    board = [["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]]
    words = m.Solution().findWords(board, ["oath", "pea", "eat", "rain"])
    eq(sorted(words), ["eat", "oath"], "223")

    m = load("solutions/backtracking-tries/225-replace-words/reference_solution.py")
    eq(
        m.Solution().replaceWords(["cat", "bat", "rat"], "the cattle was rattled by the battery"),
        "the cat was rat by the bat",
        "225",
    )

    m = load("solutions/dynamic-programming-1d/226-climbing-stairs/reference_solution.py")
    eq(m.Solution().climbStairs(3), 3, "226")
    eq(m.Solution().climbStairs(2), 2, "226b")

    m = load("solutions/dynamic-programming-1d/233-coin-change/reference_solution.py")
    eq(m.Solution().coinChange([1, 2, 5], 11), 3, "233")
    eq(m.Solution().coinChange([2], 3), -1, "233b")
    eq(m.Solution().coinChange([1], 0), 0, "233c")

    m = load("solutions/dynamic-programming-1d/236-longest-increasing-subsequence/reference_solution.py")
    eq(m.Solution().lengthOfLIS([10, 9, 2, 5, 3, 7, 101, 18]), 4, "236")
    eq(m.Solution().lengthOfLIS([0, 1, 0, 3, 2, 3]), 4, "236b")
    eq(m.Solution().lengthOfLIS([7, 7, 7, 7]), 1, "236c")

    m = load("solutions/dynamic-programming-1d/249-best-time-to-buy-and-sell-stock-iv/reference_solution.py")
    eq(m.Solution().maxProfit(2, [2, 4, 1]), 2, "249")
    eq(m.Solution().maxProfit(2, [3, 2, 6, 5, 0, 3]), 7, "249b")

    m = load("solutions/dynamic-programming-1d/250-fibonacci-number/reference_solution.py")
    eq(m.Solution().fib(4), 3, "250")

    m = load("solutions/dynamic-programming-2d/251-unique-paths/reference_solution.py")
    eq(m.Solution().uniquePaths(3, 7), 28, "251")

    m = load("solutions/dynamic-programming-2d/255-edit-distance/reference_solution.py")
    eq(m.Solution().minDistance("horse", "ros"), 3, "255")
    eq(m.Solution().minDistance("intention", "execution"), 5, "255b")

    m = load("solutions/dynamic-programming-2d/257-regular-expression-matching/reference_solution.py")
    eq(m.Solution().isMatch("aa", "a"), False, "257a")
    eq(m.Solution().isMatch("aa", "a*"), True, "257b")
    eq(m.Solution().isMatch("ab", ".*"), True, "257c")
    eq(m.Solution().isMatch("aab", "c*a*b"), True, "257d")
    eq(m.Solution().isMatch("mississippi", "mis*is*p*."), False, "257e")
    eq(m.Solution().isMatch("", ".*"), True, "257f")

    m = load("solutions/dynamic-programming-2d/259-burst-balloons/reference_solution.py")
    eq(m.Solution().maxCoins([3, 1, 5, 8]), 167, "259")
    eq(m.Solution().maxCoins([1, 5]), 10, "259b")

    m = load("solutions/dynamic-programming-2d/270-profitable-schemes/reference_solution.py")
    eq(m.Solution().profitableSchemes(5, 3, [2, 2], [2, 3]), 2, "270")
    eq(m.Solution().profitableSchemes(10, 5, [2, 3, 5], [6, 7, 8]), 7, "270b")

    m = load("solutions/bit-math-geometry/271-number-of-1-bits/reference_solution.py")
    eq(m.Solution().hammingWeight(11), 3, "271")

    m = load("solutions/bit-math-geometry/274-sum-of-two-integers/reference_solution.py")
    eq(m.Solution().getSum(1, 2), 3, "274")
    eq(m.Solution().getSum(2, 3), 5, "274b")
    eq(m.Solution().getSum(-1, 1), 0, "274c")
    eq(m.Solution().getSum(-2, -3), -5, "274d")

    m = load("solutions/bit-math-geometry/284-max-points-on-a-line/reference_solution.py")
    eq(m.Solution().maxPoints([[1, 1], [2, 2], [3, 3]]), 3, "284")
    eq(m.Solution().maxPoints([[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]]), 4, "284b")

    m = load("solutions/bit-math-geometry/296-valid-number/reference_solution.py")
    sol = m.Solution()
    for s in ["2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3", "3e+7", "+6e-1", "53.5e93", "-123.456e789"]:
        eq(sol.isNumber(s), True, f"296 true {s}")
    for s in ["abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53", ".", "e", ".e1", "1e"]:
        eq(sol.isNumber(s), False, f"296 false {s}")

    m = load("solutions/bit-math-geometry/297-fraction-to-recurring-decimal/reference_solution.py")
    eq(m.Solution().fractionToDecimal(1, 2), "0.5", "297a")
    eq(m.Solution().fractionToDecimal(2, 1), "2", "297b")
    eq(m.Solution().fractionToDecimal(4, 333), "0.(012)", "297c")
    eq(m.Solution().fractionToDecimal(-50, 8), "-6.25", "297d")

    m = load("solutions/bit-math-geometry/300-robot-bounded-in-circle/reference_solution.py")
    eq(m.Solution().isRobotBounded("GGLLGG"), True, "300a")
    eq(m.Solution().isRobotBounded("GG"), False, "300b")
    eq(m.Solution().isRobotBounded("GL"), True, "300c")

    print("ALL SMOKE TESTS PASSED")


if __name__ == "__main__":
    main()
