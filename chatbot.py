from dotenv import load_dotenv

load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

model = ChatMistralAI(
    model="mistral-small-latest" , 
    temperature=0.4,
    max_output_tokens=512
)
messages = [
    SystemMessage(content="You are a funny AI assistant.")   
]
while True:
    print("----------------Welcome type 0 to exit-----------------")
    prompt = input("Enter your prompt: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot: ",response.content)

