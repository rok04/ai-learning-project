"""Small evaluator: given JSONL of {question, answer} pairs, run the RAG API and save responses.

Usage: python llm/evaluate.py --qa llm/data/qa.jsonl --out llm/data/qa_results.jsonl
"""
import argparse
import json
import requests

def evaluate(qa_file, out_file, api_url='http://127.0.0.1:5001/query'):
    with open(qa_file, 'r', encoding='utf8') as fr, open(out_file, 'w', encoding='utf8') as fw:
        for line in fr:
            obj = json.loads(line)
            q = obj['question']
            r = requests.post(api_url, json={'query': q})
            if r.status_code == 200:
                resp = r.json()
                out = {'question': q, 'expected': obj.get('answer'), 'response': resp.get('answer'), 'contexts': resp.get('contexts')}
            else:
                out = {'question': q, 'error': r.text}
            fw.write(json.dumps(out, ensure_ascii=False) + '\n')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--qa', required=True)
    parser.add_argument('--out', required=True)
    parser.add_argument('--api', default='http://127.0.0.1:5001/query')
    args = parser.parse_args()
    evaluate(args.qa, args.out, args.api)
