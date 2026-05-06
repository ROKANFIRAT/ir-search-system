# Mini Search Engine using Python

## Description
This project is a mini search engine implemented in Python. It demonstrates the full information retrieval pipeline: preprocessing, indexing, Boolean retrieval, phrase retrieval, ranked retrieval, and bonus features.

## Features
- Document preprocessing
- Incidence matrix
- Inverted index
- Positional index
- Boolean search
- Phrase search
- Ranked retrieval using TF-IDF and cosine similarity
- Web-based graphical interface using Flask
- Bonus features:
  - Wildcard query processing
  - Spelling correction
  - Query expansion
  - Document snippets
  - Precision, Recall, and F1-score calculation

## Project Structure
```text
search_engine_project/
├── documents/
├── templates/
│   └── index.html
├── app.py
├── main.py
├── preprocessing.py
├── incidence_matrix.py
├── inverted_index.py
├── positional_index.py
├── ranking.py
├── bonus.py
├── utils.py
├── README.md
├── requirements.txt
└── report.pdf
```

## How to Run Console Version
```bash
py main.py
```

## How to Run Web Version
First install Flask:
```bash
pip install flask
```

Then run:
```bash
py app.py
```

Open in browser:
```text
http://127.0.0.1:5000
```
