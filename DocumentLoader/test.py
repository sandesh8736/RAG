from langchain_community.document_loaders import PyPDFLoader

data = PyPDFLoader("kk.pdf")

docs = data.load()

print(docs[200])
