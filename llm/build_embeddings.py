"""Build embeddings for corpus and save FAISS index + metadata.

Usage:
    python llm/build_embeddings.py --corpus llm/data/corpus.jsonl --index llm/data/faiss.index --meta llm/data/meta.jsonl
"""
import argparse
import json
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss

def build(corpus_file, index_file, meta_file, model_name='all-MiniLM-L6-v2'):
    model = SentenceTransformer(model_name)
    texts = []
    metas = []
    with open(corpus_file, 'r', encoding='utf8') as fr:
        for line in fr:
            obj = json.loads(line)
            texts.append(obj['text'])
            metas.append({'source': obj['source'], 'chunk_id': obj['chunk_id']})

    embeddings = model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    faiss.write_index(index, index_file)

    with open(meta_file, 'w', encoding='utf8') as fw:
        for m in metas:
            fw.write(json.dumps(m, ensure_ascii=False) + '\n')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--corpus', required=True)
    parser.add_argument('--index', required=True)
    parser.add_argument('--meta', required=True)
    parser.add_argument('--model', default='all-MiniLM-L6-v2')
    args = parser.parse_args()
    build(args.corpus, args.index, args.meta, args.model)
