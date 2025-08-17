from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

load_dotenv()

DB_PATH="db"

embedding_function = OpenAIEmbeddings()
db = Chroma(persist_directory=DB_PATH, embedding_function=embedding_function)

def ask():
    user_question = input("Faça sua pergunta: ")
    knowledge_base = db

    prompt_template=f""" in pt_BR
    Anwser user question: {user_question}
    with base this informations: {knowledge_base}"
    """
    
    results = db.similarity_search_with_relevance_scores(user_question, k=4)
    if len(results) == 0 or results[0][1] < 0.7:
        print("Desculpe, não consegui encontrar uma resposta.")
        return
    
    result_texts = []
    for result in results:
        text = result[0].page_content
        result_texts.append(text)
        
    knowledge_base = "\n\n----\n\n".join(result_texts)
    prompt = ChatPromptTemplate().from_template(prompt_template)
    prompt = prompt.invoke({"user_question": user_question, "knowledge_base": knowledge_base})
    model = ChatOpenAI()
    awnser_text = model.invoke(prompt)
    print("Resposta:", awnser_text.content)

ask()