# RAG question-answering bot with mutation testing

Name: Fatima Tul Zahra

Repository: https://github.com/fatima67-ui/rag-assignment-2

Python 3.12, Linux, macOS or WSL (mutmut does not run on plain Windows).

## Setup
    python3 -m venv .venv && source .venv/bin/activate
    pip install -r requirements.txt

## Run the bot
Install Ollama (https://ollama.com), then:

    ollama pull llama3.2:1b
    python app.py

## Evaluate retrieval (downloads all-MiniLM-L6-v2 on first run)
    python eval/evaluate.py

The figures in report.pdf and eval/results.txt were produced with an int8 ONNX copy of the same
model, so scores from sentence-transformers can differ slightly.

## Tests and mutation testing
    pytest --cov=src
    mutmut run
    mutmut results

Tests use fake embedder and fake model and run offline.

## Reproduce the baseline
    git checkout baseline
    rm -rf mutants && mutmut run
    git checkout main

## Layout
src/rag.py (pipeline), embedders.py and app.py (real model adapters, not mutated),
tests/, docs/ (11 documents), eval/ (questions, script, results).
