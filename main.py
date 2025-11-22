from src.workflow.pipeline import run_research_agent

if __name__ == "__main__":
    query = "How AI is affecting Global IT Services Industry"
    run_research_agent(query)
    print("🎉 Research Report Generated Successfully!")