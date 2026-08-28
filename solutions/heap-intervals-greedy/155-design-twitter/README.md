# 155. Design Twitter

LeetCode: https://leetcode.com/problems/design-twitter/

Difficulty: Medium

Pattern: Heap / Intervals / Greedy

Personal Status: TODO

## Problem in Plain English

Design a tiny Twitter: users post tweets, follow and unfollow others, and a news feed returns the 10 most recent tweets from a user plus the people they follow, newest first. A user always sees their own posts. Follow relations are one-way.

## Pattern Recognition

Each user owns a time-stamped tweet list. A global clock totally orders posts. Followers live in a set per user. The feed is a k-way merge of a few short tails: take up to 10 recent tweets from each relevant user and extract the 10 largest timestamps with a heap.

## Brute Force Approach

On each getNewsFeed, scan every tweet ever posted, filter by follow set, sort by time. Correct, but the scan grows without bound.

### Complexity

Time: O(T log T) per feed

Space: O(T + F)

## Optimal Approach

postTweet appends (clock, tweetId) onto that user's list and bumps the clock. follow adds followeeId to followerId's set, ignoring self-follows. unfollow uses discard so a missing edge is a no-op. getNewsFeed unions the follow set with the user, pushes each person's last 10 tweets onto a max-heap keyed by -time, and pops until 10 ids are collected.

## Why It Works

A global monotonic clock makes recency a single integer, so merging by timestamp is well-defined even when users post at 'the same moment' in real time. Capping each contributor at 10 tweets is enough because the feed cannot contain more than 10 items; older posts from one user cannot outrank those 10. Including the user in the people set is the 'see your own tweets' rule. discard on unfollow keeps the structure safe when the edge never existed.

## Walkthrough

u1 posts 101 (t=0), u2 posts 102 (t=1), u1 follows u2, u1 posts 103 (t=2).
getNewsFeed(u1): people {1, 2}; candidates (2, 103), (0, 101), (1, 102). Heap pops 103 then 102 then 101. Feed [103, 102, 101].
u1 unfollows u2. Next feed only {1}: [103, 101].
A later getNewsFeed(u2) is just u2's own [102] because u2 never followed u1.

## Complexity

Time: O(1) post/follow; O(u log u) feed

Space: O(T + F)

## Alternative Approaches

Merge like k sorted lists: push only each user's latest tweet, then walk backward along that user's list as you pop. Same 10-item cap, fewer heap entries when someone has a long history.

## Edge Cases

- Feed of a user who has never posted and follows nobody: empty list.
- Unfollow a user you never followed: no error.
- Follow yourself: ignored; own tweets are already included.
- More than 10 tweets among the follow graph: only the newest 10 ids, newest first.
- A followee with hundreds of tweets: only their last 10 can enter the heap.

## Common Mistakes

- Sorting by tweetId instead of the clock; ids are not recency.
- Forgetting to include the user's own tweets in the feed.
- Using remove instead of discard on unfollow and crashing when the edge is absent.
- Returning oldest-first because the heap used +time instead of -time.
- Mutable default dict/list bugs if someone writes following = {} on the class.

## Interview Takeaway

Design Twitter is per-user tweet logs plus a follow set; the feed is a heap merge of a few short tails by timestamp.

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
