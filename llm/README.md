# LLM / RAG scaffold for Psychological (medical) textbooks

This folder contains a minimal, privacy-conscious Retrieval-Augmented Generation (RAG) scaffold you can use to build a small LLM-based assistant over a few textbooks.

Overview
- `data/textbooks/` : place textbook .txt files here (not included for privacy reasons)
- `prepare_corpus.py` : chunk textbooks into passages and write JSONL
- `build_embeddings.py` : compute embeddings and build a FAISS index
- `rag_api.py` : minimal Flask API that retrieves top passages and calls a generator (OpenAI by default)
- `evaluate.py` : small script to evaluate answers on an input QA set

Security & compliance notes
- Do not put PHI into files here. For real clinical data, follow local privacy/regulatory policies.

Quick start (example)
1. Create a folder `llm/data/textbooks` and add .txt files (one per book).
2. Create a virtualenv and install dependencies: `pip install -r llm/requirements.txt`.
3. Run: `python llm/prepare_corpus.py --in llm/data/textbooks --out llm/data/corpus.jsonl`.
4. Build embeddings: `python llm/build_embeddings.py --corpus llm/data/corpus.jsonl --index llm/data/faiss.index`.
5. Start API: set `OPENAI_API_KEY` and run `python llm/rag_api.py`.

If you prefer self-hosted generation, update `rag_api.py` to use a local model from `transformers`.
