"""
Sprint Problem: 005
Problem: Top K Frequent Elements
Pattern: Arrays & Hashing
Difficulty: Medium
LeetCode: https://leetcode.com/problems/top-k-frequent-elements/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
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
