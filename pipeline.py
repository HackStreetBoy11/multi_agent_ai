from agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)


def run_research_pipeline(topic: str):

    state = {}

    # SEARCH
    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            (
                "user",
                f"""
Conduct research on:

{topic}

Provide sources, URLs and summaries.
"""
            )
        ]
    })

    state["search_result"] = (
        search_result["messages"][-1].content
    )

    # READER

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"""
Based on these search results:

{state['search_result'][:1000]}

Extract the most important insights.
If URLs are available, scrape them.
"""
            )
        ]
    })

    state["reader_result"] = (
        reader_result["messages"][-1].content
    )

    # WRITER

    research_combined = f"""
Search Results:

{state['search_result']}

Reader Insights:

{state['reader_result']}
"""

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    # CRITIC

    state["critique"] = critic_chain.invoke({
        "report": state["report"]
    })

    return state