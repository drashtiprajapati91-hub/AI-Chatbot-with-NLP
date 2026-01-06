import nltk
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import WordNetLemmatizer

# DOWNLOAD REQUIRED DATA
nltk.download('punkt')
nltk.download('punkt_tab')   # 🔴 IMPORTANT LINE
nltk.download('wordnet')

lemmatizer = WordNetLemmatizer()

corpus = """
Hello, how can I help you?
Hi, how are you?
I am an AI chatbot built using NLP.
I can answer basic questions.
Python is a programming language.
NLP stands for Natural Language Processing.
NLTK is used for NLP tasks.
Machine learning helps systems learn automatically.
Artificial Intelligence is the future.
"""

sent_tokens = nltk.sent_tokenize(corpus)

def preprocess(text):
    tokens = nltk.word_tokenize(text.lower())
    return [lemmatizer.lemmatize(token) for token in tokens if token not in string.punctuation]

def get_response(user_input):
    sent_tokens.append(user_input)
    vectorizer = TfidfVectorizer(tokenizer=preprocess)
    tfidf = vectorizer.fit_transform(sent_tokens)

    similarity = cosine_similarity(tfidf[-1], tfidf)
    index = similarity.argsort()[0][-2]
    score = similarity[0][index]

    sent_tokens.pop()

    if score == 0:
        return "Sorry, I didn't understand that."
    else:
        return sent_tokens[index]
