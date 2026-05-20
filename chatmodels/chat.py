from dotenv import load_dotenv
import os

load_dotenv()

# from langchain.chat_models import init_chat_model

# model = init_chat_model(
#     "mistral-medium-3-5",
# )

# response = model.invoke("What is AI?")

# print(response.content)

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Pro",
)

model  = ChatHuggingFace(llm=llm)

response = model.invoke("how to loose feelin for someone whome we really love")

print(response.content)