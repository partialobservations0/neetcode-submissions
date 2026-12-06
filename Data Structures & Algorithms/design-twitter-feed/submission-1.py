class Twitter:

    def __init__(self):
        self.published_tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.published_tweets[userId].append((self.count, tweetId))
        self.count += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        ids  = self.follows[userId] 
        ids.add(userId)
        heap = []
        for followeeId in ids: 
            if followeeId in self.published_tweets:
                index = len(self.published_tweets[followeeId]) - 1 
                timestamp, tweetId = self.published_tweets[followeeId][index]
                heapq.heappush(heap, (-timestamp, tweetId, followeeId, index-1))
        result = []
        while heap and len(result) < 10:
            neg_timestamp, tweetId, followeeId, index = heapq.heappop(heap)
            result.append(tweetId)

            if index >= 0:
                timestamp, next_tweet_id = self.published_tweets[followeeId][index]

                heapq.heappush(
                    heap,
                    (-timestamp, next_tweet_id, followeeId, index - 1)
                )
        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)