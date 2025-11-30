# main.py

from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector_proto import retriever
from preprocess import preprocess_text   

# Load model
model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about a South + North Indian restaurant.

Here are some relevant customer reviews:
{reviews}

Now answer the question clearly and accurately:
{question}
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

while True:
    print("=========================================================================")
    question = input("Enter your question about the restaurant: (q to quit) ")

    if question.lower() == "q":
        break

    # 🔥 NLP preprocessing added
    clean_question = preprocess_text(question)

    # 🔥 Use clean text for retrieval
    docs = retriever.invoke(clean_question)

    # Combine retrieved reviews into a formatted block
    reviews_text = "\n\n".join([f"- {d.page_content}" for d in docs])

    # 🔥 Pass original question to model (best practice)
    result = chain.invoke({
        "reviews": reviews_text,
        "question": question
    })

    print("\n--- ANSWER ------------------------------------------------------------")
    print(result)
    print("----------------------------------------------------------------------\n")
