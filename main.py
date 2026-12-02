from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever   # retriever must be defined in your vector.py

# Initialize LLM
model = OllamaLLM(model="llama3.2")

# Prompt template
template = """ 
You are an expert in answering questions about a pizza restaurant.
Here are some relevant reviews: {reviews}
Here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)

# Build chain
chain = prompt | model

# Interactive loop
while True:
    question = input("Ask Question (q to quit): ")

    if question.lower() == "q":
        break
 

    # Get relevant reviews from retriever
    reviews_docs = retriever.invoke(question)
    reviews_text = " ".join([doc.page_content for doc in reviews_docs])

    # Run chain
    result = chain.invoke({"reviews": reviews_text, "question": question})
    print(result)
