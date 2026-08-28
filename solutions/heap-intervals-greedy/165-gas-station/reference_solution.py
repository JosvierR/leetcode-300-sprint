"""
Sprint Problem: 165
Problem: Gas Station
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/gas-station/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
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
