from extract import extract_news 
from transform import transform_news 
from load import load_news 

def run_pipeline():
    try:
        staging_news = extract_news() 

        if not staging_news:
            print("No artices found!")
            return 
        
        transformed_news = transform_news(staging_news)

        if transformed_news.empty:
            print("No transformed data!")

        loaded_news = load_news(transformed_news)

        if loaded_news:
            print("Succefully run the pipeline")

    except Exception as e:
        print(f"Pipeline Failed: {e}")