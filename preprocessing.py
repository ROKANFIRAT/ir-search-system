import os
import re

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "have", "in", "is", "it", "its", "of", "on", "or", "that",
    "the", "their", "this", "to", "was", "were", "will", "with", "such",
    "can", "how", "inside", "over", "into", "using", "used"
}

def simple_stem(word):
    endings = ["ization", "ational", "fulness", "ousness", "iveness", "tional",
               "ingly", "edly", "ing", "ed", "ly", "es", "s"]
    for ending in endings:
        if word.endswith(ending) and len(word) > len(ending) + 3:
            return word[:-len(ending)]
    return word

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = text.split()
    tokens = [word for word in tokens if word not in STOP_WORDS]
    tokens = [simple_stem(word) for word in tokens]
    return tokens

def load_documents(folder_path="documents"):
    documents = {}
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"Documents folder not found: {folder_path}")
    for filename in sorted(os.listdir(folder_path)):
        if filename.endswith(".txt"):
            doc_id = filename.replace(".txt", "")
            path = os.path.join(folder_path, filename)
            with open(path, "r", encoding="utf-8", errors="ignore") as file:
                documents[doc_id] = file.read()
    return documents

def preprocess_documents(documents):
    return {doc_id: preprocess_text(text) for doc_id, text in documents.items()}
