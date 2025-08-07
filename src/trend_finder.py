from gnews import GNews

# Retrieval the top 3 news based on keyword
def retrieve_top_news(keyword):
    """
    Retrieves the top 3 news based on keyword from Google News.

    Args:
    keyword (str): The keyword to search for in Google News.

    Returns:
    list: A list of dictionaries, each containing the title, description, and link of a news.
    """
    google_news = GNews(language="en", country="IN", max_results=1)
    top_news = google_news.get_news(keyword)
    if not top_news:
        print("No news articles found!")
        return " ", " "
    descriptions = [news["description"] for news in top_news]
    title = [news["title"] for news in top_news]
    return title[0], descriptions[0]
