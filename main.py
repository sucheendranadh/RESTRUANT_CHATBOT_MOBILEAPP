# preprocess.py
import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


nltk.download("stopwords")
nltk.download("wordnet")

stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()

def clean_text(text):
    """Lowercase, remove symbols, and clean text"""
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)
    return text

def remove_stopwords(text):
    """Remove stopwords"""
    return " ".join(word for word in text.split() if word not in stop_words)

def lemmatize(text):
    """Lemmatize words"""
    return " ".join(lemmatizer.lemmatize(word) for word in text.split())



def preprocess_text(text):
    """Full preprocessing pipeline"""
    text = clean_text(text)
    text = remove_stopwords(text)
    text = lemmatize(text)
    return text
