# AI Blog Creator

## Overview

AI Blog Creator is an automated blog generation system that fetches trending news topics from Google News, summarizes them, and creates engaging blog posts using the `openai/gpt-oss-20b` large language model (LLM) hosted on Hugging Face. This project leverages LangChain for prompt engineering and interaction with the LLM.

## Features

- Fetches trending news articles from Google News using the `gnews` library.
- Summarizes news content using a dedicated prompt.
- Generates engaging and creative blog posts from the summary using a detailed, storytelling-driven prompt.
- Utilizes the `openai/gpt-oss-20b` model via the Hugging Face Hub.
- Provides a simple web interface using Streamlit for easy interaction.

## Tech Stack

- **Python** (Core development)
- **LangChain** (LLM framework)
- **Hugging Face Hub** (LLM model hosting)
- **gnews** (Google News API)
- **python-dotenv** (Environment variable management)
- **Streamlit** (Web UI)

## Installation

### 1. Clone the Repository

```sh
git clone https://github.com/your-username/AI-Blog-Creator.git
cd AI-Blog-Creator
```

### 2. Create a Virtual Environment

```sh
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```

### 3. Install Dependencies

```sh
pip install -r requirements.txt
```

## Configuration

Set up your Hugging Face API key in a `.env` file:

```sh
HUGGINGFACE_TOKEN_API=your_api_key_here
```

## Usage

This project has two ways to generate content:

### 1. Command-Line Interface (CLI)

Run the main script to generate blog content. You will be prompted to enter a keyword.

```sh
python src/main.py
```

### 2. Web Interface (Streamlit)

Run the Streamlit app to use the web-based interface.

```sh
streamlit run src/app.py
```

### Example Workflow (CLI)

1. The application prompts the user for a keyword.
2. It fetches the top news article from Google News related to the keyword.
3. A summary of the article is generated.
4. The summary is then transformed into a creative and engaging blog post.
5. The final blog post is printed to the console.

### Example Workflow (Web Interface)

1. Enter a keyword in the sidebar text input.
2. Click the "Generate Blog Post" button.
3. The application fetches the news, generates a summary, and crafts the blog post.
4. The results are displayed on the main page.

## Roadmap

- Support for more LLM models
- Improve prompt engineering for better content quality
- UI dashboard for easier blog generation
