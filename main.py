from dotenv import load_dotenv
#from langchain_mistralai import ChatMistralAI
from langchain_ollama import ChatOllama

load_dotenv()

 
model = ChatOllama(model ="qwen2.5:0.5b", tempature =0)

result = model.invoke("hello")

print(result.content)