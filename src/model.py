from langchain_huggingface import HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()
hf_token = os.getenv('HUGGINGFACE_TOKEN_API')

def gpt_oss_20b_llm():
    llm = HuggingFaceEndpoint(
        repo_id="openai/gpt-oss-20b",
        task="text-generation",
        do_sample=False,
        repetition_penalty=1.03
    )
    return llm
