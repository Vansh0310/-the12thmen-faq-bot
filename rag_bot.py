from sentence_transformers import SentenceTransformer , util
from groq import Groq
from dotenv import load_dotenv
import pickle
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open("faq_embeddings.pkl", "rb") as file:
    data = pickle.load(file)
    chunks = data["chunks"]
    embeddings = data["embeddings"]

model = SentenceTransformer("all-MiniLM-L6-v2")

question = input("Ask a question about The 12th Men: ")

question_embedding = model.encode(question)
score = util.cos_sim(question_embedding, embeddings)[0]
best_index = score.argmax()
relevant_chunk = chunks[best_index]

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful support assistant for The 12th Men. "
                       "Answer the user's question using ONLY the FAQ information "
                       "provided below. If the answer isn't in the provided "
                       "information, say you don't know.\n\n"
                       f"FAQ information:\n{relevant_chunk}"       },
        {
            "role": "user",
            "content": question
        }
    ]
)

answer = response.choices[0].message.content
print(f"\n--- Answer ---\n{answer}")