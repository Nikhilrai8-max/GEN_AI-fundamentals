from dotenv import load_dotenv

load_dotenv()
from langchain.chat_models import init_chat_model

# model = init_chat_model("llama-3.1-8b-instant", model_provider="groq")
# try:
# 	response = model.invoke("Hello, how are you?")
# 	print(response.content)
# except Exception as e:
# 	print("Model invocation failed:", e)
# 	print("Check that the model name and provider are correct and that credentials are set.")

from langchain_mistralai import ChatMistralAI

model = ChatMistralAI(
    model="mistral-small-latest" , 
    temperature=0.4,
    max_output_tokens=512
)

response = model.invoke("what is role of temperature in LLMs?")
print(response.content)

