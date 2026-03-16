from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import os
from dotenv import load_dotenv
load_dotenv()


llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-Coder-Next",
    task="conversational",
    huggingfacehub_api_token=os.environ["HF_TOKEN"],
)

model = ChatHuggingFace(
    llm=llm,
    max_tokens=300,
    temperature=1.5
    )

result = model.invoke("5 line poem on Jujutsu Kaisen")
print(result.content)