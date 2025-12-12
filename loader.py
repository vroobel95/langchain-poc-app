import os

def load_documents(path: str="docs"):
    documents = []
    for filename in os.listdir(path):
        if filename.endswith(".txt") or filename.endswith(".md"):
            full_path = os.path.join(path, filename)

            with open(full_path, "r", encoding="utf-8") as file:
                content = file.read()

            documents.append({"title": filename, "text": content})

    return documents