def build_positional_index(processed_documents):
    positional_index = {}
    for doc_id, terms in processed_documents.items():
        for position, term in enumerate(terms):
            if term not in positional_index:
                positional_index[term] = {}
            if doc_id not in positional_index[term]:
                positional_index[term][doc_id] = []
            positional_index[term][doc_id].append(position)
    return dict(sorted(positional_index.items()))

def phrase_search(phrase, positional_index):
    words = phrase.lower().split()
    if not words:
        return []
    if any(word not in positional_index for word in words):
        return []
    candidate_docs = set(positional_index[words[0]].keys())
    for word in words[1:]:
        candidate_docs &= set(positional_index[word].keys())
    results = []
    for doc_id in candidate_docs:
        first_positions = positional_index[words[0]][doc_id]
        for start_pos in first_positions:
            found = True
            for i in range(1, len(words)):
                if start_pos + i not in positional_index[words[i]][doc_id]:
                    found = False
                    break
            if found:
                results.append(doc_id)
                break
    return sorted(results)

def print_positional_sample(positional_index, limit=15):
    print("\nPOSITIONAL INDEX SAMPLE")
    print("-" * 70)
    for term, doc_positions in list(positional_index.items())[:limit]:
        print(f"{term}: {doc_positions}")
