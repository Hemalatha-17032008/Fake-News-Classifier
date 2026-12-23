import re
from functools import lru_cache
import nltk
for r in ['stopwords', 'wordnet']:
    nltk.download(r, quiet=True)
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Keep negation words because they change meaning
STOP = set(stopwords.words('english')) - {'not', 'no', 'nor', 'never', 'against'}
lemmatizer = WordNetLemmatizer()

@lru_cache(maxsize=200000)
def lemma(word):
    return lemmatizer.lemmatize(word)

def clean_text(text):
    text = str(text)
    text = re.sub(r'^.{0,100}?\(Reuters\)\s*-\s*', '', text, flags=re.I)  # source tag
    text = text.lower()
    text = re.sub(r'\breuters\b', ' ', text)
    text = re.sub(r'http\S+|www\.\S+', ' ', text)      # links
    text = re.sub(r"n['\u2019]t\b", ' not', text)      # isn't -> is not
    text = re.sub(r'[^a-z\s]', ' ', text)              # punctuation, numbers, symbols
    tokens = text.split()                              # tokenization, extra spaces
    return ' '.join(lemma(w) for w in tokens if w not in STOP and len(w) > 1)
