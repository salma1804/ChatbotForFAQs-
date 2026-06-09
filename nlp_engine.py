# ============================================================
# nlp_engine.py — The brain of the chatbot
#
# This file does all the NLP work:
#   1. Preprocessing  → clean raw text
#   2. TF-IDF         → convert text to numbers
#   3. Cosine Similarity → find the most similar FAQ
# ============================================================

import re
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from faqs import FAQS

# Download NLTK resources (runs once, safe to call repeatedly)
nltk.download('punkt',     quiet=True)
nltk.download('punkt_tab', quiet=True)
nltk.download('stopwords', quiet=True)


# ============================================================
# STEP 1 — Preprocessing
#
# Goal: turn messy human text into clean tokens the computer
#       can compare mathematically.
#
# Example:
#   Input:  "What ARE your Opening-Hours???"
#   Output: "what open hour"
# ============================================================

stemmer   = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(text: str) -> str:
    """
    Clean and normalize a piece of text.

    Steps:
      1. Lowercase everything         → "Hello" becomes "hello"
      2. Remove punctuation           → "hours???" becomes "hours"
      3. Tokenize (split into words)  → "open hours" → ["open", "hours"]
      4. Remove stopwords             → drop "what", "are", "your", etc.
      5. Stem each word               → "opening" → "open", "hours" → "hour"
      6. Rejoin into a single string  → ["open", "hour"] → "open hour"
    """

    # 1. Lowercase
    text = text.lower()

    # 2. Remove punctuation (replace with space so words don't merge)
    text = text.translate(str.maketrans(string.punctuation, ' ' * len(string.punctuation)))

    # 3. Remove extra whitespace
    text = re.sub(r'\s+', ' ', text).strip()

    # 4. Tokenize (split into list of words)
    tokens = word_tokenize(text)

    # 5. Remove stopwords and stem
    cleaned = []
    for token in tokens:
        if token not in stop_words and len(token) > 1:
            stemmed = stemmer.stem(token)  # e.g. "running" → "run"
            cleaned.append(stemmed)

    # 6. Rejoin into a string (TF-IDF needs strings, not lists)
    return ' '.join(cleaned)


# ============================================================
# STEP 2 — Build the TF-IDF Matrix
#
# TF-IDF stands for Term Frequency–Inverse Document Frequency.
#
# In plain English:
#   - Words that appear often in ONE document but rarely across
#     all others are considered important for that document.
#   - Common words like "the", "is", "a" appear everywhere, so
#     TF-IDF gives them a low score automatically.
#
# We build this matrix ONCE at startup (not on every query)
# because it's the same for every user question.
# ============================================================

# Build a combined string for each FAQ by joining question + tags
# This makes matching more robust (tags act as extra synonyms)
def build_faq_corpus(faqs):
    corpus = []
    for faq in faqs:
        combined = faq['question'] + ' ' + ' '.join(faq.get('tags', []))
        corpus.append(preprocess(combined))
    return corpus


FAQ_CORPUS = build_faq_corpus(FAQS)

# TfidfVectorizer learns the vocabulary from the corpus and
# converts each document into a numerical vector.
vectorizer = TfidfVectorizer()
faq_matrix = vectorizer.fit_transform(FAQ_CORPUS)
#
# faq_matrix is now a 2D array:
#   rows    = each FAQ entry
#   columns = each unique word in the vocabulary
#   values  = TF-IDF score (how important that word is for that FAQ)


# ============================================================
# STEP 3 — Cosine Similarity
#
# Given the user's question (as a vector), we compute how
# similar it is to each FAQ vector.
#
# Cosine similarity returns a value between 0 and 1:
#   1.0 = identical meaning
#   0.0 = completely unrelated
#
# We pick the FAQ with the highest score.
# ============================================================

CONFIDENCE_THRESHOLD = 0.15  # below this → "I don't know"

def find_best_match(user_question: str) -> dict:
    """
    Given a raw user question string, return the best FAQ match.

    Returns a dict with:
      - answer       : the FAQ answer text
      - question     : the matched FAQ question
      - score        : similarity score (0–1)
      - matched      : True if score is above threshold
    """

    # Preprocess the user's question the same way we did the FAQs
    cleaned_question = preprocess(user_question)

    if not cleaned_question:
        return {
            "answer":   "Please type a question so I can help you!",
            "question": None,
            "score":    0.0,
            "matched":  False,
        }

    # Convert user question to a TF-IDF vector
    # (using the SAME vectorizer that was fitted on FAQs)
    user_vector = vectorizer.transform([cleaned_question])

    # Compute cosine similarity between user vector and ALL faq vectors
    # Result is a 1D array of scores, one per FAQ
    scores = cosine_similarity(user_vector, faq_matrix).flatten()

    # Find the index of the highest score
    best_idx   = int(np.argmax(scores))
    best_score = float(scores[best_idx])

    if best_score < CONFIDENCE_THRESHOLD:
        return {
            "answer":   "I'm not sure I understand your question. Could you rephrase it? You can also ask me about topics like internships, tasks, certificates, or how to contact us.",
            "question": None,
            "score":    best_score,
            "matched":  False,
        }

    return {
        "answer":   FAQS[best_idx]['answer'],
        "question": FAQS[best_idx]['question'],
        "score":    round(best_score, 3),
        "matched":  True,
    }


# ============================================================
# Quick test — run this file directly to verify it works:
#   python3 nlp_engine.py
# ============================================================
if __name__ == '__main__':
    tests = [
        "How do I apply?",
        "Is it remote?",
        "Will I get paid?",
        "Do I need a certificate?",
        "pizza recipe",  # should return low confidence
    ]
    print("\n=== NLP Engine Test ===\n")
    for q in tests:
        result = find_best_match(q)
        print(f"Q: {q}")
        print(f"   Matched FAQ : {result['question']}")
        print(f"   Score       : {result['score']}")
        print(f"   Answer      : {result['answer'][:80]}...")
        print()