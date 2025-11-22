from dotenv import load_dotenv
from src.llm.llama_model import LlamaModel

load_dotenv()  # Load environment variables from a .env file if present

llm = LlamaModel()._initialize_pipeline()

def summarize(text: str) -> str:
    """Generate a summary for the given text using the Gemini model."""
    prompt = f"Summarize the following text:\n\n{text}\n\nSummary:"
    response = llm.invoke(prompt)
    print("Summary Response:", response)
    return response.content.strip()