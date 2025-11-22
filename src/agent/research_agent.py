from langchain.agents import create_agent
from src.tools.search_tool import search_tool
from src.tools.scrapper_tool import scrapper_tool
from src.tools.summarize_tool import summarize
from src.tools.markdown_tool import write_markdown
from src.llm.llama_model import LlamaModel
from langchain_core.tools import Tool
from langchain.messages import SystemMessage, HumanMessage

llm = LlamaModel()._initialize_pipeline()
print(llm)


class ResearchAgent:
    def __init__(self):
        self.agent = create_agent(
            model=llm,
            tools=[
                search_tool(),
                scrapper_tool(),
                Tool(
                    name="summarize",
                    func=summarize,
                    description="Use this tool to generate summaries of long texts or articles.",
                ),
                Tool(
                    name="write_markdown",
                    func=write_markdown,
                    description="Use this tool to write content to a markdown file.",
                ),
            ],
            system_prompt="You are a helpful assistant",
        )

    def run(self, query: str) -> str:
        return self.agent.invoke(
            {"messages": [{"role": "user", "content": query}]},
            context={"user_role": "expert"},
        )
