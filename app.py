# app.py
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import os

# Import your existing modules: vector_proto should expose retriever;
# and your chain creation file should expose `chain` OR create it here.
# Example: vector_proto.py defines `retriever`. main_chain.py defines `chain`.
from vector_proto import retriever
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from preprocess import preprocess_text  # your preprocessing pipeline

app = FastAPI()

# allow all origins for development (change for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Build the prompt chain (same template you used)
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

class AskRequest(BaseModel):
    question: str

class AskResponse(BaseModel):
    answer: str

@app.post("/ask", response_model=AskResponse)
async def ask(req: AskRequest):
    q_original = req.question
    q = preprocess_text(q_original)

    # retrieve docs (k nearest)
    docs = retriever.invoke(q)  # returns list of Document
    if docs:
        reviews_text = "\n\n".join([f"- {d.page_content}" for d in docs])
    else:
        reviews_text = "No relevant reviews found."

    out = chain.invoke({"reviews": reviews_text, "question": q_original})
    # chain.invoke may return a string or object depending on your wrapper
    answer_text = out if isinstance(out, str) else str(out)

    return {"answer": answer_text}
