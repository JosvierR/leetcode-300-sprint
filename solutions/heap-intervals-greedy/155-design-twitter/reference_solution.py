"""
Sprint Problem: 155
Problem: Design Twitter
Pattern: Heap / Intervals / Greedy
Difficulty: Medium
LeetCode: https://leetcode.com/problems/design-twitter/

Reference implementation used for study.
Personal implementation belongs in my_solution.py.
"""

import heapq
from collections import defaultdict
from typing import List

class Twitter:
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
