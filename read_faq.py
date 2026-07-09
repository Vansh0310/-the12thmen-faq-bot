with open("faq.md", "r") as file:
    content = file.read()

chunks = content.split("### ")

chunks = chunks[1: ]  # Skip the first chunk which is before the first "### "

print(f"Found {len(chunks)} chunks. \n")

print("--- First chunks: ---")
print(chunks[0])