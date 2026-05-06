from flask import Flask, render_template, request
import os
import re
from collections import defaultdict

app = Flask(__name__)

DOCUMENTS_FOLDER = "documents"

STOP_WORDS = {
    "the", "is", "are", "a", "an", "and", "or", "in", "on", "of", "to",
    "for", "with", "this", "that", "it", "as", "by", "be", "was", "were"
}


def read_documents():
    documents = {}

    for i, filename in enumerate(sorted(os.listdir(DOCUMENTS_FOLDER)), start=1):
        if filename.endswith(".txt"):
            path = os.path.join(DOCUMENTS_FOLDER, filename)
            with open(path, "r", encoding="utf-8", errors="ignore") as file:
                documents[f"D{i:02d}"] = {
                    "filename": filename,
                    "text": file.read()
                }

    return documents


def preprocess(text):
    original = text
    lower = text.lower()
    clean = re.sub(r"[^a-zA-Z0-9\s]", " ", lower)
    tokens = clean.split()
    final_tokens = [word for word in tokens if word not in STOP_WORDS]

    return {
        "original": original,
        "lower": lower,
        "clean": clean,
        "tokens": tokens,
        "final_tokens": final_tokens
    }


def build_indexes():
    documents = read_documents()

    preprocessing = {}
    vocabulary = set()
    inverted_index = defaultdict(list)
    positional_index = defaultdict(lambda: defaultdict(list))

    for doc_id, data in documents.items():
        steps = preprocess(data["text"])
        preprocessing[doc_id] = {
            "filename": data["filename"],
            "steps": steps
        }

        tokens = steps["final_tokens"]
        vocabulary.update(tokens)

        for position, term in enumerate(tokens, start=1):
            if doc_id not in inverted_index[term]:
                inverted_index[term].append(doc_id)

            positional_index[term][doc_id].append(position)

    vocabulary = sorted(vocabulary)
    doc_ids = list(documents.keys())

    incidence_matrix = {}
    for term in vocabulary:
        incidence_matrix[term] = []
        for doc_id in doc_ids:
            tokens = preprocessing[doc_id]["steps"]["final_tokens"]
            incidence_matrix[term].append(1 if term in tokens else 0)

    return documents, preprocessing, vocabulary, doc_ids, incidence_matrix, inverted_index, positional_index


def search(query, preprocessing):
    query_tokens = preprocess(query)["final_tokens"]
    results = []

    for doc_id, data in preprocessing.items():
        doc_tokens = data["steps"]["final_tokens"]
        matched = [word for word in query_tokens if word in doc_tokens]

        if matched:
            results.append({
                "doc_id": doc_id,
                "filename": data["filename"],
                "matched": matched,
                "score": len(matched)
            })

    return query_tokens, results


@app.route("/", methods=["GET", "POST"])
def home():
    documents, preprocessing, vocabulary, doc_ids, incidence_matrix, inverted_index, positional_index = build_indexes()

    query = ""
    query_tokens = []
    results = []

    if request.method == "POST":
        query = request.form.get("query", "")
        query_tokens, results = search(query, preprocessing)

    return render_template(
        "index.html",
        query=query,
        query_tokens=query_tokens,
        results=results,
        preprocessing=preprocessing,
        vocabulary=vocabulary,
        doc_ids=doc_ids,
        incidence_matrix=incidence_matrix,
        inverted_index=inverted_index,
        positional_index=positional_index
    )


if __name__ == "__main__":
    app.run(debug=True)