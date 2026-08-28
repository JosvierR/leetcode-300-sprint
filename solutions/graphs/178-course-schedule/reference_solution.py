"""
Sprint Problem: 178
Problem: Course Schedule
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/course-schedule/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from typing import List

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        for course, pre in prerequisites:
            graph[pre].append(course)

        WHITE, GRAY, BLACK = 0, 1, 2
        color = [WHITE] * numCourses

        def has_cycle(node: int) -> bool:
            if color[node] == GRAY:
                return True
            if color[node] == BLACK:
                return False
            color[node] = GRAY
            for nxt in graph[node]:
                if has_cycle(nxt):
                    return True
            color[node] = BLACK
            return False

        for course in range(numCourses):
            if color[course] == WHITE and has_cycle(course):
                return False
        return True
