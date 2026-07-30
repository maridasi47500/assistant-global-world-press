import newspaper 
class Mynews():


    def __init__(self, hey='http://cnn.com'):
        print("hey! (newspaper)")
        cnn_paper = newspaper.build(hey, number_threads=3)
        print("hey! (category urls)")
        print(cnn_paper.category_urls())
        
        # ['https://cnn.com', 'https://money.cnn.com', 'https://arabic.cnn.com',
        # 'https://cnnespanol.cnn.com', 'http://edition.cnn.com',
        # 'https://edition.cnn.com', 'https://us.cnn.com', 'https://www.cnn.com']
        
        article_urls = [article.url for article in cnn_paper.articles]
        self.articles = cnn_paper.articles
        print("hey! (3 category urls)")
        print(article_urls[:3])
        
        
        #article = cnn_paper.articles[0]
        #article.download()
        #article.parse()
        #
        #print(article.title)

    def wow(self):
        myarticles={}
        for x in range(10):
            try:
                article = self.articles[x]
                article.download()
                if article.config.use_meta_language:
                  # If we use the autodetected language, this config attribute will be true
                  mylanguage=article.meta_lang
                else:
                  mylanguage=article.config.language
                article.parse()
                myarticles[x]={'title': article.title, 'url': article.url, 'mylanguage': mylanguage}
                
                print(article.title, dict(article))
            except:
                print("oh no")
        return myarticles
