def wildcard_search(pattern, vocabulary):
    pattern = pattern.lower()
    if pattern.endswith("*"):
        prefix = pattern[:-1]
        return sorted([term for term in vocabulary if term.startswith(prefix)])
    if pattern.startswith("*"):
        suffix = pattern[1:]
        return sorted([term for term in vocabulary if term.endswith(suffix)])
    return [pattern] if pattern in vocabulary else []

def edit_distance(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        dp[i][0] = i
    for j in range(len(b) + 1):
        dp[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(dp[i - 1][j] + 1, dp[i][j - 1] + 1, dp[i - 1][j - 1] + cost)
    return dp[-1][-1]

def spelling_correction(word, vocabulary):
    word = word.lower()
    if word in vocabulary:
        return word
    if not vocabulary:
        return word
    return min(vocabulary, key=lambda term: edit_distance(word, term))

def document_snippet(text, query, window=8):
    query_words = set(query.lower().split())
    words = text.split()
    for i, word in enumerate(words):
        cleaned = word.lower().strip(".,!?;:")
        if cleaned in query_words:
            start = max(0, i - window)
            end = min(len(words), i + window + 1)
            return " ".join(words[start:end])
    return " ".join(words[:25])

def precision_recall_f1(retrieved, relevant):
    retrieved = set(retrieved)
    relevant = set(relevant)
    precision = len(retrieved & relevant) / len(retrieved) if retrieved else 0
    recall = len(retrieved & relevant) / len(relevant) if relevant else 0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    return round(precision, 4), round(recall, 4), round(f1, 4)

def query_expansion(query):
    synonyms = {
        "ai": ["artificial", "intelligence"],
        "search": ["retrieval", "engine"],
        "web": ["internet", "application"],
        "security": ["secure", "privacy"]
    }
    terms = query.lower().split()
    expanded = terms[:]
    for term in terms:
        expanded.extend(synonyms.get(term, []))
    return " ".join(dict.fromkeys(expanded))
