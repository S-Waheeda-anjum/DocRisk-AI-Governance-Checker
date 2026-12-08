
"""TF-IDF retrieval over policy sentences for evidence discovery."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def split_sentences(text):
    # Preserve source sentences as evidence quotes; line breaks also delimit clauses.
    pieces = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip(" \t•-*") for p in pieces if p.strip(" \t•-*")]

class TfidfRetriever:
    def __init__(self, sentences):
        self.sentences = list(sentences)
        self.vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
        self.matrix = self.vectorizer.fit_transform(self.sentences) if self.sentences else None

    def search(self, query, top_k=5):
        if self.matrix is None:
            return []
        q = self.vectorizer.transform([query])
        scores = cosine_similarity(q, self.matrix).ravel()
        ranked = sorted(enumerate(scores), key=lambda x: x[1], reverse=True)
        return [{"sentence": self.sentences[i], "score": float(score), "index": i}
                for i, score in ranked[:top_k] if score > 0]
