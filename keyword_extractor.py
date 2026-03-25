from sklearn.feature_extraction.text import TfidfVectorizer
import re


def preprocess_text(text):

    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)

    return text


def extract_keywords(text, top_n=10):

    processed_text = preprocess_text(text)

    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1,3)  # this enables phrases
    )

    tfidf_matrix = vectorizer.fit_transform([processed_text])

    feature_names = vectorizer.get_feature_names_out()

    scores = tfidf_matrix.toarray()[0]

    word_scores = dict(zip(feature_names, scores))

    sorted_keywords = sorted(word_scores, key=word_scores.get, reverse=True)

    return sorted_keywords[:top_n]