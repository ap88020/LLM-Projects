from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import (
    AIMessage,
    SystemMessage,
    HumanMessage
)
model = init_chat_model(
    "mistral-medium-3-5",
)

print("---------------- WELCOME Type:0 to exist -----------------")

messages = [
    SystemMessage(content="You are a funny AI Agent")
]

while True:
    prompt = input("You : ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print(f"Bot : {response.content}")