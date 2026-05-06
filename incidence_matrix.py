def build_incidence_matrix(processed_documents):
    vocabulary = sorted(set(term for terms in processed_documents.values() for term in terms))
    matrix = {}
    for term in vocabulary:
        matrix[term] = {}
        for doc_id, terms in processed_documents.items():
            matrix[term][doc_id] = 1 if term in terms else 0
    return matrix

def search_incidence(term, matrix):
    term = term.lower()
    if term not in matrix:
        return []
    return [doc_id for doc_id, value in matrix[term].items() if value == 1]

def print_matrix_sample(matrix, limit=15):
    print("\nINCIDENCE MATRIX SAMPLE")
    print("-" * 70)
    terms = list(matrix.keys())[:limit]
    if not terms:
        print("Matrix is empty.")
        return
    doc_ids = list(matrix[terms[0]].keys())
    print("term".ljust(20), end="")
    for doc_id in doc_ids:
        print(doc_id.rjust(8), end="")
    print()
    for term in terms:
        print(term.ljust(20), end="")
        for doc_id in doc_ids:
            print(str(matrix[term][doc_id]).rjust(8), end="")
        print()
