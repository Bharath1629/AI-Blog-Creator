import sys
from trend_finder import retrieve_top_news
from content_generator import content_summary_generation, creative_content_refine

def main():
    """
    Main function to run the blog generation process.
    """
    print("--- AI Blog Post Generator ---")
    keyword = input("Enter a keyword to find trending news: ")

    if not keyword:
        print("Keyword cannot be empty. Exiting.")
        sys.exit(1)

    print("\n1. Finding trending news...")
    trend_title, trend_description = retrieve_top_news(keyword)

    if not trend_title or not trend_description:
        print(f"Could not find any news for the keyword: '{keyword}'. Please try another.")
        return

    print("   - Found a trending article!")
    print(f"   - Title: {trend_title}")
    print("-" * 30)

    print("2. Generating news summary...")
    news_summary = content_summary_generation(trend_title, trend_description)
    print("   - Summary generated successfully.")
    print("-" * 30)

    print("3. Crafting the creative blog post...")
    blog_response = creative_content_refine(news_summary)
    print("   - Blog post created!")
    print("-" * 30)

    print("\n--- Generated Blog Post ---")
    print(blog_response)
    print("---------------------------\n")

if __name__ == "__main__":
    main()
