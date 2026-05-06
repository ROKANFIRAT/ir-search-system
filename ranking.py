import math
from collections import Counter
from preprocessing import preprocess_text

def compute_tf(terms):
    counts = Counter(terms)
    total = len(terms)
    if total == 0:
        return {}
    return {term: count / total for term, count in counts.items()}

def compute_idf(processed_documents):
    total_docs = len(processed_documents)
    vocabulary = set(term for terms in processed_documents.values() for term in terms)
    idf = {}
    for term in vocabulary:
        df = sum(1 for terms in processed_documents.values() if term in terms)
        idf[term] = math.log((total_docs + 1) / (df + 1)) + 1
    return idf

def build_tfidf_vectors(processed_documents):
    idf = compute_idf(processed_documents)
    vectors = {}
    for doc_id, terms in processed_documents.items():
        tf = compute_tf(terms)
        vectors[doc_id] = {term: tf_value * idf.get(term, 0) for term, tf_value in tf.items()}
    return vectors, idf

def cosine_similarity(vector1, vector2):
    common_terms = set(vector1.keys()) & set(vector2.keys())
    dot = sum(vector1[term] * vector2[term] for term in common_terms)
    mag1 = math.sqrt(sum(value ** 2 for value in vector1.values()))
    mag2 = math.sqrt(sum(value ** 2 for value in vector2.values()))
    if mag1 == 0 or mag2 == 0:
        return 0
    return dot / (mag1 * mag2)

def ranked_search(query, processed_documents):
    document_vectors, idf = build_tfidf_vectors(processed_documents)
    query_terms = preprocess_text(query)
    query_tf = compute_tf(query_terms)
    query_vector = {term: tf_value * idf.get(term, 0) for term, tf_value in query_tf.items()}
    scores = []
    for doc_id, doc_vector in document_vectors.items():
        score = cosine_similarity(query_vector, doc_vector)
        if score > 0:
            scores.append((doc_id, round(score, 4)))
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores

# Compatibility for older main.py versions
def rank_documents(query, processed_documents):
    return ranked_search(query, processed_documents)
