# CodeAlpha_FAQ-Chatbot

A simple chatbot that answers university admission questions. The user types a question in a chat screen, and the bot finds the best matching answer from its FAQ list.

## Features

- Answers admission questions from a list of FAQs (admission date, documents, fees, scholarships, hostel, and more)
- Understands reworded questions — the same question asked in different words gives the same answer
- Matches questions using TF-IDF and cosine similarity
- Gives a polite fallback reply ("Sorry, I do not have an answer for that question...") when the question is not related to the FAQs
- Simple chat interface with message history

## Tools Used

- Python
- Streamlit (chat interface)
- NLTK (tokenization and text cleaning)
- scikit-learn (TF-IDF and cosine similarity)

## How It Works

1. Every FAQ question is cleaned first: lowercase, tokenize, remove punctuation and stop words (`preprocessing.py`).
2. The cleaned questions are turned into numbers using TF-IDF.
3. The user's question is cleaned in the same way and compared with all FAQ questions using cosine similarity.
4. The FAQ with the highest score gives its answer. If the best score is too low (below 0.3), the bot shows the fallback reply instead of guessing.

## How to Run

1. Install the needed libraries:

pip install -r requirements.txt

2. Run the app:

streamlit run app.py

3. The app opens in your browser. Type your question in the chat box at the bottom and press Enter.

## Example

**User:** When is the admission last date?
**Bot:** Gives the admission last date answer from the FAQ list.

**User:** How can I apply for the scholarship?
**Bot:** Gives the scholarship answer from the FAQ list.

**User:** Who won the cricket match yesterday?
**Bot:** Sorry, I do not have an answer for that question. Please ask about admission, documents, fees, or scholarships, or contact the admission office for help.

## Files in This Project

- `app.py` — the main Streamlit chat app
- `faqs.py` — the FAQ questions and answers
- `preprocessing.py` — the text cleaning function
- `chatbot.py` — the terminal version of the chatbot
- `requirements.txt` — the libraries needed to run the project

## What I Learned

- What NLP is and how tokenization works
- How to clean text (lowercase, remove punctuation and stop words)
- How TF-IDF and cosine similarity match a question with the best answer
- How to build a chat interface in Streamlit and save chat history with session state

---

CodeAlpha Artificial Intelligence Internship — Task 2: Chatbot for FAQs
