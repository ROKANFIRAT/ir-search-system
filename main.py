from preprocessing import load_documents, preprocess_documents, preprocess_text
from incidence_matrix import build_incidence_matrix, search_incidence, print_matrix_sample
from inverted_index import build_inverted_index, boolean_search, print_inverted_sample
from positional_index import build_positional_index, phrase_search, print_positional_sample
from ranking import ranked_search
from bonus import wildcard_search, spelling_correction, document_snippet, precision_recall_f1, query_expansion
from utils import print_title, print_menu

def show_preprocessing_example(documents, processed_documents):
    print_title("DOCUMENT PREPROCESSING EXAMPLE")
    first_doc_id = sorted(documents.keys())[0]
    print("Document ID:", first_doc_id)
    print("\nOriginal text:")
    print(documents[first_doc_id][:800])
    print("\nProcessed terms:")
    print(processed_documents[first_doc_id][:80])

def full_demo(documents, processed_documents, incidence_matrix, inverted_index, positional_index):
    print_title("FULL PROJECT DEMONSTRATION")
    show_preprocessing_example(documents, processed_documents)
    print_matrix_sample(incidence_matrix, limit=10)
    print_inverted_sample(inverted_index, limit=10)
    print_positional_sample(positional_index, limit=10)

    print_title("BOOLEAN SEARCH EXAMPLES")
    all_doc_ids = list(documents.keys())
    for query in ["data and mining", "machine and learning", "data or security", "not cloud"]:
        print(f"Query: {query}")
        print("Results:", sorted(boolean_search(query, inverted_index, all_doc_ids)))

    print_title("PHRASE SEARCH EXAMPLES")
    for phrase in ["machine learning", "information retrieval", "cosine similarity"]:
        clean_phrase = " ".join(preprocess_text(phrase))
        print(f"Phrase: {phrase}")
        print("Results:", phrase_search(clean_phrase, positional_index))

    print_title("RANKED RETRIEVAL EXAMPLES")
    for query in ["machine learning data", "search engine index", "cosine similarity"]:
        print(f"\nQuery: {query}")
        results = ranked_search(query, processed_documents)
        for rank, (doc_id, score) in enumerate(results[:10], start=1):
            print(f"Rank {rank}: {doc_id}, similarity score = {score}")

    bonus_demo(documents, processed_documents)

def bonus_demo(documents, processed_documents):
    print_title("BONUS FEATURES DEMONSTRATION")
    vocabulary = sorted(set(term for terms in processed_documents.values() for term in terms))

    print("\n1. Wildcard query processing")
    print("mach* ->", wildcard_search("mach*", vocabulary))

    print("\n2. Spelling correction")
    wrong_word = "machne"
    print(f"{wrong_word} ->", spelling_correction(wrong_word, vocabulary))

    print("\n3. Query expansion")
    print("ai search ->", query_expansion("ai search"))

    print("\n4. Document snippets")
    query = "machine learning"
    for doc_id, score in ranked_search(query, processed_documents)[:3]:
        print(f"{doc_id} | score={score}")
        print("Snippet:", document_snippet(documents[doc_id], query))

    print("\n5. Evaluation metrics")
    retrieved = [doc_id for doc_id, score in ranked_search("machine learning", processed_documents)[:5]]
    relevant = ["doc1", "doc3", "doc6", "doc18"]
    precision, recall, f1 = precision_recall_f1(retrieved, relevant)
    print("Retrieved:", retrieved)
    print("Relevant:", relevant)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1-score:", f1)

def main():
    documents = load_documents("documents")
    processed_documents = preprocess_documents(documents)
    incidence_matrix = build_incidence_matrix(processed_documents)
    inverted_index = build_inverted_index(processed_documents)
    positional_index = build_positional_index(processed_documents)

    while True:
        print_menu()
        choice = input("\nChoose an option: ")

        if choice == "1":
            show_preprocessing_example(documents, processed_documents)
        elif choice == "2":
            print_matrix_sample(incidence_matrix)
        elif choice == "3":
            term = input("Enter term: ")
            tokens = preprocess_text(term)
            print("Results:", search_incidence(tokens[0], incidence_matrix) if tokens else [])
        elif choice == "4":
            print_inverted_sample(inverted_index)
        elif choice == "5":
            query = input("Enter Boolean query, example: data and mining: ")
            # Boolean search accepts terms and operators: AND, OR, NOT
            print("Results:", sorted(boolean_search(query, inverted_index, list(documents.keys()))))
        elif choice == "6":
            print_positional_sample(positional_index)
        elif choice == "7":
            phrase = input("Enter phrase, example: machine learning: ")
            clean_phrase = " ".join(preprocess_text(phrase))
            print("Results:", phrase_search(clean_phrase, positional_index))
        elif choice == "8":
            query = input("Enter ranked query: ")
            for rank, (doc_id, score) in enumerate(ranked_search(query, processed_documents), start=1):
                print(f"Rank {rank}: {doc_id}, similarity score = {score}")
        elif choice == "9":
            full_demo(documents, processed_documents, incidence_matrix, inverted_index, positional_index)
        elif choice == "10":
            bonus_demo(documents, processed_documents)
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
