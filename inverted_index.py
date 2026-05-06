def build_inverted_index(processed_documents):
    index = {}
    for doc_id, terms in processed_documents.items():
        for term in set(terms):
            if term not in index:
                index[term] = {"document_frequency": 0, "posting_list": []}
            index[term]["posting_list"].append(doc_id)
    for term in index:
        index[term]["posting_list"] = sorted(index[term]["posting_list"])
        index[term]["document_frequency"] = len(index[term]["posting_list"])
    return dict(sorted(index.items()))

def search_term(term, inverted_index):
    term = term.lower()
    if term in inverted_index:
        return inverted_index[term]["posting_list"]
    return []

def boolean_search(query, inverted_index, all_doc_ids):
    parts = query.lower().split()
    if len(parts) == 1:
        return set(search_term(parts[0], inverted_index))
    if len(parts) == 2 and parts[0] == "not":
        return set(all_doc_ids) - set(search_term(parts[1], inverted_index))
    if len(parts) == 3:
        left = set(search_term(parts[0], inverted_index))
        operator = parts[1]
        right = set(search_term(parts[2], inverted_index))
        if operator == "and":
            return left & right
        if operator == "or":
            return left | right
        if operator == "not":
            return left - right
    return set()

def print_inverted_sample(inverted_index, limit=15):
    print("\nINVERTED INDEX SAMPLE")
    print("-" * 70)
    for term, data in list(inverted_index.items())[:limit]:
        print(f"{term}: df={data['document_frequency']}, postings={data['posting_list']}")
