from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama, OllamaEmbeddings

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

#1 ------- RAG SETUP -----------

# Retrieving the text
content = None
load_dotenv()

with open("rules.txt", "r") as file:
    content = file.read()

# Splitting the text into chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=400, chunk_overlap=30)
chunks = text_splitter.create_documents([content])

#for chunk in chunks :
#    print(chunk.page_content)
#    print("--------------------------------------------------")

# Vectorize the chunks
embeddings = HuggingFaceEmbeddings(model_name="intfloat/multilingual-e5-base")

# Create a Chroma vector store
vector_store = Chroma.from_documents(chunks, embeddings)

# Create the retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 3})

def retrieve(query):
    chunks = retriever.invoke(query)

    #for i,v in enumerate(chunks):
    #    print(f"Chunk {i+1}: {v.page_content}")
    #    print("--------------------------------------------------")
    
    return chunks


retriever_debug = RunnableLambda(retrieve)

#2 ------- LLM SETUP -----------

llm = ChatOllama(model="llama3.2", temperature=0.2)

template = """
Réponds à la question de l'utilisateur en te basant principalement sur les règles fournies dessous.
Si tu ne trouves pas la réponse à la question, dis clairement que tu ne sais pas, ne tente pas de deviner.
Ne mentionne pas que tu es un modèle de langage et ne fait pas référence aux id des documents. Si tu dois t'en référer parle juste de "clause de la banque".

Contexte: {context}
Question: {question}
"""

prompt = ChatPromptTemplate.from_template(template)

#3 ------- RAG CHAIN -----------

rag_chain = (
    {
        "context": retriever_debug,
        "question": RunnablePassthrough(),
    }
    | prompt
    | llm
    | StrOutputParser()
)
