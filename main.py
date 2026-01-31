from src.cron.feedparser import FeedParser
from pprint import pprint as print
from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    feed = FeedParser("https://news.ycombinator.com/rss")
    return feed.get_entries()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)