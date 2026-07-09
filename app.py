from flask import Flask, request, jsonify ,render_template
from sentence_transformers import SentenceTransformer, util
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

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

def get_answer(question):
    question_embedding = model.encode(question)
    scores = util.cos_sim(question_embedding, embeddings)[0]

    top_results = scores.argsort(descending=True)[:3]

    relevant_chunks = [chunks[i] for i in top_results]

    context = "\n\n---\n\n".join(relevant_chunks)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful support assistant for The 12th Men. "
                           "Answer the user's question using ONLY the FAQ information "
                           "provided below. Some of the entries may be irrelevant — "
                           "just ignore those. If the answer truly isn't in the provided "
                           "information, say you don't know.\n\n"
                           f"FAQ information:\n{context}"
            },
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

@app.route("/ask", methods=["POST"])
def ask():
    user_question = request.json["question"]
    answer = get_answer(user_question)
    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True, port=5000)