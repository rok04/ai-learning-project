"""
Lightweight RAG demo: retrieves relevant passages from textbook and generates answers.
Does not require sentence-transformers or FAISS; uses basic TF-IDF.

Usage:
  python llm/demo_rag.py --query "What is cognitive psychology?"
"""
import argparse
import json
import os
from pathlib import Path
from collections import defaultdict
import math

def tfidf_score(query_terms, doc_terms, all_docs):
    """Simple TF-IDF scoring: higher score = more relevant."""
    score = 0.0
    for term in query_terms:
        tf = doc_terms.count(term)  # term frequency in doc
        # document frequency: how many docs contain this term
        df = sum(1 for d in all_docs if term in d)
        idf = math.log(len(all_docs) / (1 + df)) if df > 0 else 0
        score += tf * idf
    return score

def tokenize(text):
    """Simple tokenization: lowercase and split by whitespace."""
    return text.lower().split()

def load_corpus(corpus_file):
    """Load JSONL corpus."""
    docs = []
    with open(corpus_file, 'r', encoding='utf8') as f:
        for line in f:
            if line.strip():
                docs.append(json.loads(line))
    return docs

def retrieve(query, docs, top_k=3):
    """Retrieve top-k relevant passages using TF-IDF."""
    query_terms = tokenize(query)
    all_docs_tokenized = [tokenize(d['text']) for d in docs]
    
    scores = []
    for i, doc_terms in enumerate(all_docs_tokenized):
        score = tfidf_score(query_terms, doc_terms, all_docs_tokenized)
        scores.append((score, docs[i]))
    
    # Sort by score descending and return top K
    scores.sort(reverse=True, key=lambda x: x[0])
    return [doc for _, doc in scores[:top_k]]

def generate_answer(query, contexts):
    """Generate a simple answer by combining contexts (no LLM call)."""
    if not contexts:
        return "No relevant information found."
    
    answer = f"Based on the textbook:\n\n"
    for i, ctx in enumerate(contexts, 1):
        # Extract first few sentences from context
        text = ctx.get('text', '')[:200] + '...'
        source = ctx.get('source', 'Unknown')
        answer += f"[{source}] {text}\n"
    return answer

def main():
    parser = argparse.ArgumentParser(description='Lightweight RAG demo')
    parser.add_argument('--query', required=True, help='Query to answer')
    parser.add_argument('--corpus', default='llm/data/corpus.jsonl', help='Corpus path')
    parser.add_argument('--top_k', type=int, default=3, help='Top K passages to retrieve')
    args = parser.parse_args()
    
    # Load corpus
    if not os.path.exists(args.corpus):
        print(f"Corpus not found at {args.corpus}. Please run prepare_corpus.py first.")
        return
    
    docs = load_corpus(args.corpus)
    print(f"Loaded {len(docs)} passages from corpus.\n")
    
    # Retrieve relevant passages
    contexts = retrieve(args.query, docs, top_k=args.top_k)
    
    # Generate answer
    answer = generate_answer(args.query, contexts)
    
    print(f"Query: {args.query}\n")
    print(f"Answer:\n{answer}\n")
    print(f"Retrieved {len(contexts)} relevant passages.")

if __name__ == '__main__':
    main()
