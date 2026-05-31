from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

llm = ChatMistralAI(
    model="mistral-small-latest",
    temperature=0
)

# Search Agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
    )

# Reader Agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )

# Writer Chain
writer_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a professional research report writer."
    ),
    (
        "human",
        """
Topic: {topic}

Research Gathered:
{research}

Write a detailed report with:

# Introduction

# Key Findings

# Analysis

# Conclusion

# Sources

Use markdown formatting.
"""
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a research evaluator."
    ),
    (
        "human",
        """
Evaluate the following report.

Report:
{report}

Respond exactly in this format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

Verdict:
...
"""
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()