import feedparser

class FeedParser:
    
    def __init__(self, url: str):
        self.url = url
        self.feed = feedparser.parse(url)

    def get_entries(self):
        return self.feed.entries