from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

base_path = "base"

def createDb():
    docs = loading_documents()
    chunks = split_chunks(docs)
    vectorize(chunks)

def loading_documents():
    loader = PyPDFDirectoryLoader(base_path, glob="**/*.pdf")
    docs = loader.load()
    return docs

def split_chunks(docs):
    separator = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=500,
        length_function=len,
        add_start_index=True
    )
    chunks = separator.split_documents(docs)
    return chunks

def vectorize(chunks):
    db = Chroma.from_documents(chunks, OpenAIEmbeddings(), persist_directory="db")
    print("Database created successfully.")
createDb()
    