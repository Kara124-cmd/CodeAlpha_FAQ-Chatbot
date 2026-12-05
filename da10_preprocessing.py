
import nltk

# Download required NLTK resources
nltk.download("punkt_tab", quiet=True)
nltk.download("stopwords", quiet=True)

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Load English stop words
stop_words = set(stopwords.words("english"))


def preprocess(text):

    # Convert text to lowercase
    text = text.lower()

    # Split sentence into words
    tokens = word_tokenize(text)

    # Remove punctuation and common words
    clean_tokens = []

    for token in tokens:

        if token.isalpha() and token not in stop_words:
            clean_tokens.append(token)

    return clean_tokens
