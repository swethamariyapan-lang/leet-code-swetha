class Twitter:

    def __init__(self):
        self.tweets = []
        self.following = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append((userId, tweetId))

    def getNewsFeed(self, userId: int):
        followees = self.following.get(userId, set())
        followees.add(userId)

        return [tweetId for uid, tweetId in self.tweets
                if uid in followees][-10:][::-1]

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following.get(followerId, set()).discard(followeeId)