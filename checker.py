"""The brain of ProofTrail: finds evidence for each sentence and gives a verdict."""
import re
from dataclasses import dataclass

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics.pairwise import cosine_similarity

from training_data import EXAMPLES

SUPPORTED = "Supported"
CONFLICT = "Conflict"
NOT_FOUND = "Not found"

NEGATIONS = {"not", "no", "never", "none", "cannot", "without"}


@dataclass
class Result:
    sentence: str
    verdict: str
    confidence: float
    evidence: str
    source: str
    reason: str


def split_sentences(text):
    """Split text into sentences. Decimals such as 4.5 are not split."""
    text = re.sub(r"\n\s*\n", ". ", text)  # a blank line ends a sentence
    text = re.sub(r"\s+", " ", text)
    parts = re.split(r"(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if len(p.strip(" .!?")) > 3]


def content_words(text):
    """Meaningful words only, with a very simple plural trim."""
    words = re.findall(r"[a-z]+", text.lower())
    return {
        w[:-1] if len(w) > 3 and w.endswith("s") else w
        for w in words
        if w not in ENGLISH_STOP_WORDS and w not in NEGATIONS
    }


def numbers(text):
    """All numbers in the text, so that 1,200 and 1200 match."""
    found = re.findall(r"\d+(?:[.,]\d+)*", text)
    return {re.sub(r",(?=\d{3})", "", n).replace(",", ".") for n in found}


def is_negated(text):
    lowered = text.lower()
    words = set(re.findall(r"[a-z]+", lowered))
    return bool(words & NEGATIONS) or "n't" in lowered


def features(claim, passage):
    """Turn a (claim, passage) pair into numbers the model can learn from."""
    claim_words = content_words(claim)
    passage_words = content_words(passage)
    shared = claim_words & passage_words

    coverage = len(shared) / len(claim_words) if claim_words else 0.0
    union = claim_words | passage_words
    jaccard = len(shared) / len(union) if union else 0.0

    # Character n-grams catch related word forms such as "grow" and "growth"
    vectors = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5)).fit_transform(
        [claim.lower(), passage.lower()]
    )
    char_similarity = cosine_similarity(vectors[0], vectors[1])[0][0]

    return [coverage, jaccard, char_similarity]


def train_model():
    """Train a small classifier: is this passage evidence for this claim?"""
    X = [features(claim, passage) for claim, passage, _ in EXAMPLES]
    y = [label for _, _, label in EXAMPLES]
    model = LogisticRegression()
    model.fit(X, y)
    return model


def check(draft, sources, model):
    """
    draft   : the text to verify
    sources : dict of {file name: file text}
    """
    passages = [
        (name, sentence)
        for name, text in sources.items()
        for sentence in split_sentences(text)
    ]
    if not passages:
        return []

    results = []
    for claim in split_sentences(draft):
        rows = [features(claim, passage) for _, passage in passages]
        scores = model.predict_proba(rows)[:, 1]
        best = int(scores.argmax())
        score = float(scores[best])
        source, evidence = passages[best]

        if score < 0.5:
            results.append(Result(claim, NOT_FOUND, 1 - score, "", "",
                                  "No passage in your sources is close enough."))
            continue

        extra = numbers(claim) - numbers(evidence)
        if extra:
            verdict = CONFLICT
            reason = f"Number(s) not in the evidence: {', '.join(sorted(extra))}"
        elif is_negated(claim) != is_negated(evidence):
            verdict = CONFLICT
            reason = "One says 'not' and the other does not."
        else:
            verdict = SUPPORTED
            reason = "Wording matches and no conflicts were detected."

        results.append(Result(claim, verdict, score, evidence, source, reason))
    return results