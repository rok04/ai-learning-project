"""Minimal RAG API: retrieve top-k passages from FAISS and generate answer via OpenAI.

Set environment variable `OPENAI_API_KEY` to use OpenAI. To use a local generator, replace
the `generate_answer` implementation with a `transformers` pipeline.
"""
import os
import json
from flask import Flask, request, jsonify
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import openai

app = Flask(__name__)

# Paths (adjust if needed)
INDEX_PATH = os.environ.get('RAG_INDEX', 'llm/data/faiss.index')
META_PATH = os.environ.get('RAG_META', 'llm/data/meta.jsonl')
EMB_MODEL = os.environ.get('EMB_MODEL', 'all-MiniLM-L6-v2')

# Load index and meta
if not os.path.exists(INDEX_PATH):
    raise FileNotFoundError(f"FAISS index not found at {INDEX_PATH}. Build it first.")
index = faiss.read_index(INDEX_PATH)
with open(META_PATH, 'r', encoding='utf8') as fr:
    metas = [json.loads(l) for l in fr]

embedder = SentenceTransformer(EMB_MODEL)

def retrieve(query, top_k=5):
    q_emb = embedder.encode([query], convert_to_numpy=True)
    D, I = index.search(q_emb, top_k)
    results = []
    for idx in I[0]:
        if idx < len(metas):
            results.append(metas[idx])
    return results

def generate_answer(query, contexts):
    # Default: use OpenAI completion with context appended
    api_key = os.environ.get('OPENAI_API_KEY')
    if not api_key:
        raise EnvironmentError('OPENAI_API_KEY not set. Set it or implement local generator.')
    openai.api_key = api_key
    prompt = 'Answer the user query using the provided contexts. If not enough information, say so.\n'
    for i, c in enumerate(contexts, 1):
        prompt += f'Context {i}: {c.get("text","[text missing]")}\n'
    prompt += f'\nUser: {query}\nAnswer:'
    resp = openai.Completion.create(model='text-davinci-003', prompt=prompt, max_tokens=256, temperature=0.0)
    return resp.choices[0].text.strip()

@app.route('/query', methods=['POST'])
def query():
    data = request.json
    q = data.get('query')
    k = int(data.get('top_k', 5))
    if not q:
        return jsonify({'error': 'query field required'}), 400
    q_emb = embedder.encode([q], convert_to_numpy=True)
    D, I = index.search(q_emb, k)
    contexts = []
    for idx in I[0]:
        if idx < len(metas):
            # We don't have stored text in meta by default; user can extend meta to include text
            contexts.append(metas[idx])
    # Optionally load raw texts if meta includes path and chunk id
    raw_texts = []
    for m in contexts:
        if 'source' in m and 'chunk_id' in m:
            try:
                src = os.path.join('llm', 'data', 'textbooks', m['source'])
                with open(src, 'r', encoding='utf8') as fr:
                    text = fr.read()
                # naive re-chunk to find chunk
                chunk_size = 500
                overlap = 50
                tokens = text.split()
                i = m['chunk_id'] * (chunk_size - overlap)
                raw = ' '.join(tokens[i:i+chunk_size])
            except Exception:
                raw = '[source text unavailable]'
            raw_texts.append({'meta': m, 'text': raw})
        else:
            raw_texts.append({'meta': m, 'text': '[no text in meta]'})

    # Generate answer (this uses OpenAI by default)
    answer = generate_answer(q, raw_texts)
    return jsonify({'answer': answer, 'contexts': raw_texts})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001)
