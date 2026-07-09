from sentence_transformers import SentenceTransformer
import pickle

with open("faq.md", "r") as file:
    content = file.read()

chunks = content.split("### ")
chunks = chunks[1:]  # Skip the first chunk which is before the first "### "

print(f"Loaded {len(chunks)} chunks .")

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(chunks)
print(f"Created {len(embeddings)} embeddings.")
print(f"Each embedding has {len(embeddings[0])} numbers.")

with open("faq_embeddings.pkl", "wb") as file:
    pickle.dump({"chunks": chunks, "embeddings": embeddings}, file)

print("Saved chunks + embeddings to faq_embeddings.pkl")