"""
Sprint Problem: 193
Problem: Accounts Merge
Pattern: Graphs
Difficulty: Medium
LeetCode: https://leetcode.com/problems/accounts-merge/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

from collections import defaultdict
from typing import Dict, List

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        parent: Dict[str, str] = {}
        email_to_name: Dict[str, str] = {}

        def find(email: str) -> str:
            while parent[email] != email:
                parent[email] = parent[parent[email]]
                email = parent[email]
            return email

        def union(a: str, b: str) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for account in accounts:
            name = account[0]
            emails = account[1:]
            for email in emails:
                if email not in parent:
                    parent[email] = email
                email_to_name[email] = name
                union(emails[0], email)

        groups: Dict[str, List[str]] = defaultdict(list)
        for email in parent:
            groups[find(email)].append(email)

        merged: List[List[str]] = []
        for root, emails in groups.items():
            merged.append([email_to_name[root]] + sorted(emails))
        return merged
