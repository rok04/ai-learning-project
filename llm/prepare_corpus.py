"""Prepare textbook corpus: read .txt files, chunk into passages, write JSONL.

Usage:
    python llm/prepare_corpus.py --in llm/data/textbooks --out llm/data/corpus.jsonl
"""
import argparse
import os
import json
from pathlib import Path

def chunk_text(text, chunk_size=500, overlap=50):
    tokens = text.split()
    i = 0
    chunks = []
    while i < len(tokens):
        chunk = tokens[i:i+chunk_size]
        chunks.append(' '.join(chunk))
        i += chunk_size - overlap
    return chunks

def prepare(in_dir, out_file, chunk_size=500, overlap=50):
    in_dir = Path(in_dir)
    out_file = Path(out_file)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    with out_file.open('w', encoding='utf8') as fw:
        for p in sorted(in_dir.glob('*.txt')):
            text = p.read_text(encoding='utf8')
            chunks = chunk_text(text, chunk_size=chunk_size, overlap=overlap)
            for i, c in enumerate(chunks):
                doc = {
                    'source': str(p.name),
                    'chunk_id': i,
                    'text': c
                }
                fw.write(json.dumps(doc, ensure_ascii=False) + '\n')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--in', dest='in_dir', required=True)
    parser.add_argument('--out', dest='out_file', required=True)
    parser.add_argument('--chunk', type=int, default=500)
    parser.add_argument('--overlap', type=int, default=50)
    args = parser.parse_args()
    prepare(args.in_dir, args.out_file, args.chunk, args.overlap)
