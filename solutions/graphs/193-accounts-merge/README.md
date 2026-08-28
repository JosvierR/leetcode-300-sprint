# 193. Accounts Merge

LeetCode: https://leetcode.com/problems/accounts-merge/

Difficulty: Medium

Pattern: Graphs

Personal Status: TODO

## Problem in Plain English

Each account is a name followed by one or more emails. Two accounts belong to the same person if they share at least one email (transitivity applies). Merge those accounts: one name, then every distinct email sorted lexicographically. Different people may share a name, so the name is a label, not an identity key. Identity is the email graph.

## Pattern Recognition

Union-Find on emails, not on account indices. Union every email in an account with the account's first email. After processing, group emails by find(root), sort each group, and prefix the stored name.

## Brute Force Approach

Treat accounts as nodes; if two accounts share an email, merge their email sets. Repeated pairwise scans are O(A^2 * emails) and messy to keep transitive. Building an email-to-accounts map plus DFS on accounts is the graph equivalent of Union-Find.

### Complexity

Time: O(A^2 * M)

Space: O(N)

## Optimal Approach

For each account, map every email to the person's name and union all of that account's emails together. Path-compressed find. Then bucket emails by their root. Each bucket becomes [name] + sorted(emails). Order of buckets does not matter.

## Why It Works

Sharing an email is an equivalence relation on emails once you close under accounts: if account X has {a,b} and Y has {b,c}, then a,b,c are one person. Union-Find maintains that closure. Names ride along because every email in a component came from accounts of the same person; the problem guarantees no two people share an email.

## Walkthrough

Accounts: [Ann, ann@x.com, a@x.com], [Ann, a@x.com, ann2@x.com], [Bob, bob@x.com]. First account unions ann@x.com with a@x.com. Second unions a@x.com with ann2@x.com, so all three Ann emails share a root. Bob stays separate. Sorted Ann group: a@x.com, ann2@x.com, ann@x.com. Output two lists. A fourth account [Ann, other@x.com] with no shared email stays a second Ann person.

## Complexity

Time: O(N log N)

Space: O(N)

## Alternative Approaches

Build email -> list of account ids, then DFS/BFS on accounts that share an email. Collect emails in a set per component and sort. Same complexity, more adjacency bookkeeping.

## Edge Cases

- One account with a single email
- Same name on two accounts that do not share emails: two output rows
- A chain of accounts that only meet pairwise, still one merged person
- Duplicate email listed twice inside one account

## Common Mistakes

- Unioning by name, which wrongly merges two people named John
- Forgetting to sort emails in each group
- Leaving the name out or putting it after the emails
- Not unioning every email in an account to a common representative

## Interview Takeaway

Merge accounts on the email graph with Union-Find; the name is only a label on the component.

## Reference Solution

See `reference_solution.py`.

## My Solution

See `my_solution.py`.

## Personal Review

[ ] Attempted on LeetCode

[ ] Solved without help

[ ] Needed a hint

[ ] Reviewed reference solution

[ ] Re solved independently

[ ] Interview ready
