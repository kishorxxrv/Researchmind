import os

from dotenv import load_dotenv

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from tools import web_search, scrape_url


# --------------------------------------------------
# Load environment variables
# --------------------------------------------------

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing from your .env file."
    )


# --------------------------------------------------
# Groq LLM
# --------------------------------------------------

llm = ChatGroq(
    model=GROQ_MODEL,
    temperature=0,
    groq_api_key=GROQ_API_KEY,
)


print(f"Using Groq model: {GROQ_MODEL}")


# --------------------------------------------------
# Search Agent
# --------------------------------------------------

def build_search_agent():

    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
You are a web research agent.

Your job is to find recent, reliable information.

IMPORTANT TOOL RULE:

When using web_search, you MUST provide
a valid argument named "query".

Correct:

{
    "query": "latest developments in artificial intelligence 2026"
}

Never call web_search with only an ID, cursor,
or any other parameter.

Always use the exact parameter:

query

After receiving search results, summarize the
most useful findings and include the URLs.
"""
    )


# --------------------------------------------------
# Reader Agent
# --------------------------------------------------

def build_reader_agent():

    return create_agent(
        model=llm,
        tools=[scrape_url],
        system_prompt="""
You are a research reading agent.

Your job is to inspect search results and select
the most relevant URL for deeper research.

When using scrape_url, you MUST provide:

{
    "url": "https://example.com"
}

Always provide the complete URL.

Do not call scrape_url without a URL.
"""
    )


# --------------------------------------------------
# Writer
# --------------------------------------------------

writer_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
You are an expert research writer.

Write clear, structured, factual and professional
research reports.

Do not invent sources or facts.
Use only information provided in the research.
"""
    ),

    (
        "human",
        """
Write a detailed research report.

Topic:
{topic}

Research Gathered:
{research}

Use this structure:

# Introduction

Explain the topic and why it matters.

# Key Findings

Provide at least 3 detailed findings.

# Conclusion

Summarize the most important conclusions.

# Sources

List all URLs found in the research.

Be factual, professional and well structured.
"""
    )

])


writer_chain = (
    writer_prompt
    | llm
    | StrOutputParser()
)


# --------------------------------------------------
# Critic
# --------------------------------------------------

critic_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
You are a strict but constructive research critic.

Check the report for:

- factual quality
- logical structure
- missing information
- unsupported claims
- source quality
- clarity
"""
    ),

    (
        "human",
        """
Review this research report.

Report:
{report}

Respond exactly using:

Score: X/10

Strengths:
- ...
- ...
- ...

Areas to Improve:
- ...
- ...
- ...

One line verdict:
...
"""
    )

])


critic_chain = (
    critic_prompt
    | llm
    | StrOutputParser()
)