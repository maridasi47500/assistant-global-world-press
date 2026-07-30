from newsfetch.discovery import NewsSiteURLExtractor
class Mynews():


    def __init__(self, hey):
        print("hey!")
    def wow(self):
        site = NewsSiteURLExtractor(news_domain='https://www.bbc.com', limit=10)
        for article in site.articles:

            print(article)
        return site.articles
