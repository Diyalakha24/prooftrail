# 🔎 ProofTrail

> **Is your writing actually backed up by your sources? A source-checking project built with Python, scikit-learn and Streamlit.**

**ProofTrail** checks a summary, report or AI-generated answer **sentence by sentence** against your source documents. It shows the evidence it found and tells you what to double-check. 🕵️‍♀️

It runs **on your own computer**, with **no API key**, no account and no cost.

---

## ✨ Project Highlights

* 📄 Upload **TXT, Markdown or PDF** source documents
* 🧠 Uses a **machine learning model** to decide what counts as evidence
* 🔢 Catches **numbers that don't match** the source
* 🚫 Catches a missing or extra **"not"**
* 🔗 Shows the **evidence sentence** and the file it came from
* 📥 Download your results as a **CSV report**
* ☕ Includes fun, fictional **café sample data**
* 🧪 Comes with **automated tests**
* 🔒 Your documents are not sent to an AI service

---

## 🚦 The Verdicts

| Verdict | What it means |
| --- | --- |
| 🟢 **Supported** | A matching passage was found with no conflicts |
| 🔴 **Conflict** | A matching passage was found, but a number or a "not" disagrees |
| 🟡 **Not found** | Nothing in your sources is close enough |

### ☕ Example

| Draft sentence | Source says | Result |
| --- | --- | --- |
| Quarterly revenue was R240,000. | Revenue for the quarter was R240,000. | 🟢 Supported |
| Coffee sales increased by 25%... | Coffee sales increased by 15%... | 🔴 Conflict |
| The cafe offers delivery. | The cafe does not offer delivery. | 🔴 Conflict |
| The owner plans to sell franchises... | *Nothing* | 🟡 Not found |

---

## 🛠️ Tech Stack

| Technology | Purpose |
| --- | --- |
| 🐍 **Python** | Core programming language |
| 🤖 **scikit-learn** | TF-IDF similarity and logistic regression |
| 🎈 **Streamlit** | Web interface |
| 🐼 **pandas** | CSV report |
| 📄 **pypdf** | Reading PDF files |
| 🧪 **pytest** | Automated testing |

---

## 🏗️ How It Works

```text
📄 Source documents        ✍️ Your draft
          │                      │
          └──────────┬───────────┘
                     ▼
          ✂️  Split into sentences
                     ▼
          📐  Compare the wording
                     ▼
          🤖  Model picks the best evidence
                     ▼
          🔢  Check numbers and "not"
                     ▼
        🟢 Supported  🔴 Conflict  🟡 Not found
```

1. **Three features** compare each pair of sentences: word coverage, word overlap and character n-gram similarity.
2. A **logistic regression model**, trained on 32 hand-written examples, scores how likely a passage is to be evidence.
3. **Simple rules** then look for conflicts in the best match.

---

## 🚀 Getting Started

You need **Python 3.12 or newer**.

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Diyalakha24/prooftrail.git
cd prooftrail
```

### 2️⃣ Windows

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m streamlit run app.py
```

### 3️⃣ macOS

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

Then click **Check my writing** and watch it work! 🎉

---

## 🧪 Running the Tests

Windows:

```powershell
.venv\Scripts\python -m pytest
```

macOS:

```bash
.venv/bin/python -m pytest
```

The **5 tests** cover supported sentences, wrong numbers, flipped meaning, unrelated sentences and decimals.

---

## 📁 Project Structure

```text
prooftrail/
│
├── app.py               🎈 Web interface
├── checker.py           🧠 Matching and verdicts
├── training_data.py     📚 Examples the model learns from
├── requirements.txt     📦 Dependencies
├── conftest.py          ⚙️ Test setup
│
├── sample_data/         ☕ Fictional demo files
│   ├── source_report.txt
│   └── draft_summary.txt
│
└── tests/               🧪 Automated tests
    └── test_checker.py
```

---

## ⚠️ Limitations

* 🔤 It compares wording, so heavily reworded sentences can be missed
* 🤔 It does not understand meaning the way a large language model does
* ✅ "Supported" means no conflict was detected, not that it is proven true
* 📚 The training set is small, and accuracy has not been measured
* 🖼️ Scanned PDFs cannot be read

---

## 💡 Future Improvements

* 🧬 Sentence embeddings to handle reworded sentences
* 📊 A bigger training set with measured accuracy
* 🖍️ Highlighting evidence inside the original document
* ☁️ Deploying the app online

---

## 🤖 AI Disclosure

An AI assistant (**Claude**) generated the project idea, code and documentation. I set up the project, ran it and tested it on my own machine.

---

## 👩‍💻 Author

**Diya Lakha**

Aspiring **Software Developer | Data Analyst | BI Analyst**
