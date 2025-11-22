from src.agent.research_agent import ResearchAgent

def run_research_agent(query: str) -> str:
    agent = ResearchAgent()
    
    prompt = f"""
    Your job is to research the topic: {query}

    You MUST:
    1. Search the web
    2. Pick top 3 URLs
    3. Scrape each URL
    4. Summarize each page
    5. Combine summaries
    6. Generate a clean markdown report
    7. Save report using write_markdown tool

    Use as many tool calls as needed.
    Begin.
    """
    return agent.run(prompt)