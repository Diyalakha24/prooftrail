# 🔎 ProofTrail

**Is your writing actually backed up by your sources?**

ProofTrail checks a draft (a summary, report or AI-generated answer) sentence by sentence against source documents. It shows the evidence for each sentence and gives a verdict:

| Verdict | Meaning |
|---|---|
| Supported | A matching passage was found with no conflicts |
| Conflict | A matching passage was found, but a number or a "not" disagrees |
| Not found | Nothing in the sources is close enough |

It runs fully on your own computer. No API key is needed and no data is sent to an AI service.

## How it works

1. Source documents (TXT, MD or PDF) are split into sentences.
2. Each draft sentence is compared with every source sentence using three features: word coverage, word overlap and character n-gram similarity (TF-IDF).
3. A logistic regression model (scikit-learn), trained on hand-written examples, picks the best evidence and decides whether it is close enough.
4. Simple rules then look for mismatched numbers and negation.

## Run it

Windows:

```
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

macOS:

```
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Run the tests with `python -m pytest` using the same virtual environment.

## Limitations

- It matches wording, so a heavily reworded sentence can show as "Not found".
- It does not understand meaning the way a large language model does.
- "Supported" means no conflict was detected, not that the sentence is proven true.
- The training set is small and hand-written.
- Scanned PDFs (pictures of text) cannot be read.

## Ideas for next versions

- Sentence embeddings to handle reworded sentences
- A bigger training set with measured accuracy
- Highlighting the evidence inside the original document