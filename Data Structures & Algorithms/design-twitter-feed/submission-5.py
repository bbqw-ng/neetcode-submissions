class Twitter:

    def __init__(self):
        self.tweetIdentifier = 0
        self.user_following = dict()
        self.tweets = list()

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.user_following.setdefault(userId, set());
        package = (self.tweetIdentifier, userId, tweetId)
        self.tweetIdentifier += 1
        self.tweets.append(package)
        
    def getNewsFeed(self, userId: int) -> List[int]:
        #heap for recency
        h = list()
        for tweet in self.tweets:
            if tweet[1] == userId or tweet[1] in self.user_following[userId]:
                heapq.heappush_max(h, tweet)
        l = min(len(h),10)
        return [heapq.heappop_max(h)[2] for x in range(l)]
        
        
            
    def follow(self, followerId: int, followeeId: int) -> None:
        #followerId = current user
        #followeeID = user that the current user wants to follow
        self.user_following.setdefault(followerId, set())
        self.user_following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        #followerId = current user
        #followeeId = user that the current user wants to unfollow
        self.user_following.setdefault(followerId, set())
        if followeeId in self.user_following[followerId]:
            self.user_following[followerId].remove(followeeId)
        

"""
a user can post tweets -> tweets are associated with their userId and the tweetID which is unique.
a user can fetch the 10 most recent tweetId's in the news feed. Every item should be posted by either the user
themselves or anybody the user is following. Most recent tweets should show first.

Users can follow other users with their respective followeeId
Users can unfollow other users with their respective followeeId.

Approach -> 
We will keep a unique tweet ID and userIds. We will add userId's into a dictionary once they poist something and initialize the respective value with a list.


"""