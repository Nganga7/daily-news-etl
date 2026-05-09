##Transform

import pandas as pd

def transform_news(articles):

    cleaned_articles = []

    for article in articles:
        cleaned_articles.append({
            "source": article.get("source",{}).get("name"),
            "author": article.get("author"),
            "title": article.get("title"),
            "description": article.get("description"),
            "publishedAt": article.get("publishedAt")     
        })

    df_articles = pd.DataFrame(cleaned_articles)

    return df_articles 