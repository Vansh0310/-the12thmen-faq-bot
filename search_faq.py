from sentence_transformers import SentenceTransformer , util
import pickle

with open("faq_embeddings.pkl", "rb") as file:
    data = pickle.load(file)
    chunks = data["chunks"]
    embeddings = data["embeddings"] 

model = SentenceTransformer("all-MiniLM-L6-v2")

question = input("Ask a question about The 12th Men: ")

question_embedding = model.encode(question)

scores = util.cos_sim(question_embedding, embeddings)[0]

best_index = scores.argmax()


print("\n--- Best matching FAQ entry ---")
print(chunks[best_index])
print(f"\n(similarity score: {scores[best_index]:.2f})")