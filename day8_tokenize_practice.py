
import nltk
nltk.download('punkt_tab')
from nltk.tokenize import word_tokenize

print("---- question ---")
questions = [
    "What is the last date of admission?",
    "How can I apply for the scholarship?",
    "What documents are required for admission?"
]

print("---- answer ---")
print(questions[0])

# write tokeziation loop

print("---- tokenization ---")
for q in questions:
    clean = q.lower()
    tokens = word_tokenize(clean)
    print(q)
    print(tokens)
    print()

