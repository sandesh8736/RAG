from dotenv import load_dotenv
#from langchain_mistralai import ChatMistralAI
from langchain_ollama import ChatOllama
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate


load_dotenv()

data = PyPDFLoader("DocumentLoader/kk.pdf")
docs = data.load()

template = ChatPromptTemplate.from_messages(
    [("system","you are a ai that summerizes the text"),
     ("human", "{data}")]
)
model = ChatOllama(model ="qwen2.5:0.5b", tempature =0)

prompt = template.format_messages(data = docs)

result = model.invoke(prompt)

print(result.content)