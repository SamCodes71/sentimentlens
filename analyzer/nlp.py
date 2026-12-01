"""Lightweight NLP utilities: sentiment, keywords, extractive summary.

Uses VADER (rule-based sentiment, bundled lexicon - no model downloads needed).
"""
import re
from collections import Counter

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

_analyzer = SentimentIntensityAnalyzer()

STOPWORDS = set("""
a about above after again all am an and any are as at be because been before being below between both but by
can did do does doing down during each few for from further had has have having he her here hers him his how i
if in into is it its itself just me more most my no nor not now of off on once only or other our out over own
same she should so some such than that the their them then there these they this those through to too under
until up very was we were what when where which while who whom why will with you your yours would could also
""".split())

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
WORD_RE = re.compile(r"[A-Za-z']+")


def sentiment(text: str) -> dict:
    scores = _analyzer.polarity_scores(text)
    compound = scores["compound"]
    if compound >= 0.05:
        label = "Positive"
    elif compound <= -0.05:
        label = "Negative"
    else:
        label = "Neutral"
    return {
        "label": label,
        "compound": round(compound, 3),
        "positive": round(scores["pos"] * 100, 1),
        "neutral": round(scores["neu"] * 100, 1),
        "negative": round(scores["neg"] * 100, 1),
    }


def tokenize(text: str) -> list[str]:
    return [w.lower() for w in WORD_RE.findall(text)]


def keywords(text: str, top_n: int = 8) -> list[tuple[str, int]]:
    words = [w for w in tokenize(text) if w not in STOPWORDS and len(w) > 2]
    return Counter(words).most_common(top_n)


def summarize(text: str, max_sentences: int = 2) -> str:
    """Frequency-based extractive summary."""
    sentences = [s.strip() for s in SENTENCE_SPLIT.split(text.strip()) if s.strip()]
    if len(sentences) <= max_sentences:
        return " ".join(sentences)
    freq = Counter(w for w in tokenize(text) if w not in STOPWORDS)
    scored = []
    for i, s in enumerate(sentences):
        words = [w for w in tokenize(s) if w not in STOPWORDS]
        score = sum(freq[w] for w in words) / (len(words) or 1)
        scored.append((score, i, s))
    top = sorted(scored, reverse=True)[:max_sentences]
    return " ".join(s for _, _, s in sorted(top, key=lambda t: t[1]))


def analyze(text: str) -> dict:
    tokens = tokenize(text)
    return {
        "sentiment": sentiment(text),
        "keywords": keywords(text),
        "summary": summarize(text),
        "word_count": len(tokens),
        "sentence_count": len([s for s in SENTENCE_SPLIT.split(text.strip()) if s]),
    }
