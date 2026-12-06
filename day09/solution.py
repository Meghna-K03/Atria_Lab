import math
from collections import Counter

CORPUS = [
    ("refund my payment please charge", "billing"),
    ("payment failed card charge declined", "billing"),
    ("where is my package shipping delay", "shipping"),
    ("package not delivered shipping late", "shipping"),
]

def tokenize(text):
    """Lowercase, split on non-alphanumeric characters; return list of tokens."""
    raise NotImplementedError

def tfidf(doc, corpus_texts):
    """Return {term: round(tf*idf, 4)} for terms in doc, terms sorted.
    tf = count/total_tokens; idf = log((1+N)/(1+df)) + 1 over corpus_texts."""
    raise NotImplementedError

def cosine(a, b):
    """Cosine similarity of two tf-idf dict vectors, round(.,4); 0.0 if either is empty."""
    raise NotImplementedError

def classify(doc, labeled_corpus):
    """Nearest-centroid-style: return the label of the corpus text with the highest
    cosine similarity to doc; break ties by the alphabetically smallest label."""
    raise NotImplementedError






#SupportIQ lab solution — Hand-Built TF-IDF Ticket Classifier


from collections import Counter
from math import log, sqrt


def tokenize(text):
    """Lowercase text and split it at non-alphanumeric characters."""
    cleaned = "".join(
        char if char.isalnum() else " "
        for char in text.lower()
    )
    return cleaned.split()


def tfidf(doc, corpus_texts):
    """Return TF-IDF weights rounded to four decimals, in sorted term order."""
    tokens = tokenize(doc)
    if not tokens:
        return {}

    term_counts = Counter(tokens)
    document_frequencies = Counter()

    for text in corpus_texts:
        # Count each term at most once per corpus document.
        document_frequencies.update(set(tokenize(text)))

    corpus_size = len(corpus_texts)
    total_tokens = len(tokens)
    weights = {}

    for term in sorted(term_counts):
        tf = term_counts[term] / total_tokens
        df = document_frequencies[term]
        idf = log((1 + corpus_size) / (1 + df)) + 1
        weights[term] = round(tf * idf, 4)

    return weights


def cosine(a, b):
    """Return cosine similarity rounded to four decimals."""
    norm_a = sqrt(sum(weight ** 2 for weight in a.values()))
    norm_b = sqrt(sum(weight ** 2 for weight in b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    dot_product = sum(
        weight * b.get(term, 0.0)
        for term, weight in a.items()
    )
    return round(dot_product / (norm_a * norm_b), 4)


def classify(doc, labeled_corpus):
    """Return the label of the most similar training example."""
    if not labeled_corpus:
        raise ValueError("labeled_corpus must contain at least one example")

    corpus_texts = [text for text, _ in labeled_corpus]
    doc_vector = tfidf(doc, corpus_texts)
    candidates = []

    for text, label in labeled_corpus:
        example_vector = tfidf(text, corpus_texts)
        similarity = cosine(doc_vector, example_vector)
        candidates.append((-similarity, label))

    # The smallest tuple gives the highest similarity, then the first label alphabetically.
    return min(candidates)[1]
	
	
assert tokenize("Refund_my CHARGE #42!") == ["refund", "my", "charge", "42"]

weights = tfidf("refund refund charge", ["refund charge", "refund"])
assert weights == {"charge": 0.4685, "refund": 0.6667}
assert list(weights) == ["charge", "refund"]

assert cosine({}, {"refund": 1.0}) == 0.0
assert cosine({"a": 1.0, "b": 1.0}, {"a": 1.0}) == 0.7071

corpus = [
    ("refund my charge", "billing"),
    ("reset my password", "account"),
]
assert classify("refund my charge", corpus) == "billing"

# Both examples score zero. The alphabetically first label wins.
assert classify("printer offline", corpus) == "account"
