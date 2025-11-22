import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from huggingface_hub import InferenceClient
from langchain.chat_models import init_chat_model, BaseChatModel

load_dotenv()  # Load environment variables from a .env file if present
hf_api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
client = InferenceClient(
        token=hf_api_token
    )

class LlamaModel:
    def __init__(self, model_name: str = os.getenv("LLM")):
        self.model_name = model_name

    def _initialize_pipeline(self) -> BaseChatModel:
        return init_chat_model("gemini-2.5-flash", model_provider="google_genai")
        
        
        