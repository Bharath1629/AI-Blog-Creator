from langchain_huggingface import ChatHuggingFace
from model import gpt_oss_20b_llm
from langchain.prompts import PromptTemplate

def content_summary_generation(news_title, news_description):
    """
    Return the summary of the news content.
    
    Args: 
    news_title (str): The title of the news.
    news_description (str): The description of the news.
    
    Return:
    str: The summary of the news content.
    """
    summarizer_chat = ChatHuggingFace(llm=gpt_oss_20b_llm(), verbose=True)
    summary_messages = [
        ("system",
        """You are an AI-powered news summarizer. Your job is to analyze a news title and description and generate a **brief but insightful summary**.
        - Capture the **core idea** of the news.
        - Keep it **concise, factual, and easy to understand**.
        - Focus on key takeaways that readers should know.
        """),
        ("human", f"Summarize the following news:\n\n"
                  f"**Title:** {news_title}\n"
                  f"**Description:** {news_description}")
    ]
    summary_response = summarizer_chat.invoke(summary_messages)
    return summary_response.content

def creative_content_refine(news_summary):
    """
    Return the refined creative content based on the news summary.
    
    Args:
    news_summary (str): The summary of the news content.
    
    Return:
    str: The refined creative content.
    """
    creative_chat = ChatHuggingFace(llm=gpt_oss_20b_llm(), verbose=True)
    prompt = """
    <SYSTEM>:
    You are an expert blog writer. Your goal is to transform a summarized news article into an **engaging, storytelling-driven, and insightful blog post**.
     </SYSTEM>
     
     <INSTRUCTION>
     ## **Tone & Style**
     - Make it **engaging, storytelling-driven, and thought-provoking**.
     - Use a **conversational yet informative** tone.
     - Hook the reader with an interesting introduction.
     - Use **analogies, metaphors, and real-world examples** to make the content compelling.

     ## **Blog Structure**
     ### **Title Related to Content**

     #### **Introduction**  
     - Start with a **catchy opening sentence** that draws readers in.
     - Briefly introduce the topic and why it's important.

     #### **Main Content**  
     - Expand on the summary in a **storytelling manner**.
     - Add **intriguing insights, possible implications, or expert opinions**.
     - Use short paragraphs for readability.

     #### **Key Takeaways**  
     - Summarize important points in an engaging way.

     #### **Conclusion**  
     - End with a question, a thought-provoking statement, or a call to action.

     Note: Ensure the blog is **not just informative but also enjoyable to read**.
    </INSTRUCTION>
    
    <USER>
    Here is a summarized news article:\n {news_summary}
    </USER>
    """
    template_prompt = PromptTemplate.from_template(template=prompt)
    formatted_prompt = template_prompt.format(news_summary=news_summary)
    blog_response = creative_chat.invoke(formatted_prompt)
    return blog_response.content
