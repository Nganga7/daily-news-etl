import requests 
from config import NEWS_API_KEY 


def extract_news():

    API_KEY = NEWS_API_KEY 

    url = f"https://newsapi.org/v2/everything?q=tesla&sortBy=publishedAt&apiKey={API_KEY}"

    try:
        raw_data = requests.get(url)

        raw_data.status_code

        staging_data = raw_data.json()

        articles = staging_data.get("articles",[])

        return articles 
    
    except Exception as e:
        print(f"Error fetching data. Error: {e}") 