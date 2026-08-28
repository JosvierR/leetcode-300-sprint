"""Additional behavioral tests beyond the flagged set."""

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
    m = load("solutions/arrays-hashing/022-first-missing-positive/reference_solution.py")
    eq(m.Solution().firstMissingPositive([1, 2, 0]), 3, "022a")
    eq(m.Solution().firstMissingPositive([3, 4, -1, 1]), 2, "022b")
    eq(m.Solution().firstMissingPositive([7, 8, 9, 11, 12]), 1, "022c")

    m = load("solutions/two-pointers/033-3sum/reference_solution.py")
    got = {tuple(sorted(t)) for t in m.Solution().threeSum([-1, 0, 1, 2, -1, -4])}
    eq(got, {(-1, -1, 2), (-1, 0, 1)}, "033")

    m = load("solutions/stack-monotonic/071-basic-calculator/reference_solution.py")
    eq(m.Solution().calculate("1 + 1"), 2, "071a")
    eq(m.Solution().calculate("2-(1+2)"), -1, "071b")
    eq(m.Solution().calculate("(1+(4+5+2)-3)+(6+8)"), 23, "071c")

    m = load("solutions/stack-monotonic/072-basic-calculator-ii/reference_solution.py")
    eq(m.Solution().calculate("3+2*2"), 7, "072a")
    eq(m.Solution().calculate(" 3/2 "), 1, "072b")
    eq(m.Solution().calculate(" 3+5 / 2 "), 5, "072c")

    m = load("solutions/stack-monotonic/078-sum-of-subarray-minimums/reference_solution.py")
    eq(m.Solution().sumSubarrayMins([3, 1, 2, 4]), 17, "078")
    eq(m.Solution().sumSubarrayMins([11, 81, 94, 43, 3]), 444, "078b")

    m = load("solutions/linked-list/108-find-the-duplicate-number/reference_solution.py")
    eq(m.Solution().findDuplicate([1, 3, 4, 2, 2]), 2, "108")

    m = load("solutions/graphs/184-reconstruct-itinerary/reference_solution.py")
    eq(
        m.Solution().findItinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]),
        ["JFK", "MUC", "LHR", "SFO", "SJC"],
        "184",
    )
    eq(
        m.Solution().findItinerary(
            [["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]
        ),
        ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"],
        "184b",
    )

    m = load("solutions/graphs/189-cheapest-flights-within-k-stops/reference_solution.py")
    eq(m.Solution().findCheapestPrice(4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1), 700, "189")
    eq(m.Solution().findCheapestPrice(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1), 200, "189b")
    eq(m.Solution().findCheapestPrice(3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0), 500, "189c")

    m = load("solutions/dynamic-programming-2d/264-dungeon-game/reference_solution.py")
    eq(m.Solution().calculateMinimumHP([[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]), 7, "264")

    m = load("solutions/bit-math-geometry/295-sum-of-two-squares/reference_solution.py")
    eq(m.Solution().judgeSquareSum(5), True, "295a")
    eq(m.Solution().judgeSquareSum(3), False, "295b")
    eq(m.Solution().judgeSquareSum(0), True, "295c")
    eq(m.Solution().judgeSquareSum(1), True, "295d")

    m = load("solutions/bit-math-geometry/296-valid-number/reference_solution.py")
    sol = m.Solution()
    eq(sol.isNumber("46.e3"), True, "296 46.e3")
    eq(sol.isNumber(" "), False, "296 space")
    eq(sol.isNumber("+."), False, "296 +.")
    eq(sol.isNumber("2e0"), True, "296 2e0")
    eq(sol.isNumber(".1"), True, "296 .1")

    m = load("solutions/bit-math-geometry/298-string-to-integer-atoi/reference_solution.py")
    eq(m.Solution().myAtoi("42"), 42, "298a")
    eq(m.Solution().myAtoi("   -42"), -42, "298b")
    eq(m.Solution().myAtoi("4193 with words"), 4193, "298c")
    eq(m.Solution().myAtoi("2147483648"), 2147483647, "298d")

    m = load("solutions/heap-intervals-greedy/161-divide-intervals-into-minimum-number-of-groups/reference_solution.py")
    eq(m.Solution().minGroups([[5, 10], [6, 8], [1, 5], [2, 3], [1, 10]]), 3, "161")

    m = load("solutions/dynamic-programming-1d/232-decode-ways/reference_solution.py")
    eq(m.Solution().numDecodings("12"), 2, "232a")
    eq(m.Solution().numDecodings("226"), 3, "232b")
    eq(m.Solution().numDecodings("06"), 0, "232c")

    m = load("solutions/dynamic-programming-2d/260-coin-change-ii/reference_solution.py")
    eq(m.Solution().change(5, [1, 2, 5]), 4, "260")

    print("EXTRA TESTS PASSED")


if __name__ == "__main__":
    main()
