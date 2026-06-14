import os
import getpass

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq

api_key = getpass.getpass("Enter your API Key: ")
os.environ["GOOGLE_API_KEY"] = api_key
os.environ["GROQ_API_KEY"] = api_key

#client = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
client =  ChatGroq(model="meta-llama/llama-4-scout-17b-16e-instruct")

print("LLM is ready!")
chat_history = [SystemMessage("You are a Coffee Expert")]

while True:
    prompt = input("User :")
    chat_history.append(HumanMessage(prompt))
    response = client.invoke(chat_history)
    print("AI:" , response.content)