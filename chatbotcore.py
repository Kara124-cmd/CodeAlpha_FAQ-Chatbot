

# Shared FAQ matching system
# Used by chatbot.py and app.py

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from day9_faqs import faqs
from da10_preprocessing import preprocess


# --------------------------------
# STEP 1: Set similarity threshold
# --------------------------------

THRESHOLD = 0.65


# --------------------------------
# STEP 2: Prepare FAQ questions
# --------------------------------

cleaned_questions = []

for faq in faqs:

    tokens = preprocess(faq["question"])

    cleaned_questions.append(" ".join(tokens))


# --------------------------------
# STEP 3: Create TF-IDF model
# --------------------------------

vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(cleaned_questions)


# --------------------------------
# STEP 4: Fallback response
# --------------------------------

FALLBACK_MESSAGE = (
    "Sorry, I do not have an answer for that question. "
    "Please ask about admission, documents, fees, or "
    "scholarships, or contact the admission office for help."
)


# --------------------------------
# STEP 5: Answer function
# --------------------------------

def get_answer(user_question):

    # Preprocess the user's question
    user_cleaned = " ".join(preprocess(user_question))

    # Reject empty or meaningless input
    if not user_cleaned.strip():

        return FALLBACK_MESSAGE, 0.0

    # Convert question into TF-IDF vector
    user_vector = vectorizer.transform([user_cleaned])

    # Calculate similarity scores
    scores = cosine_similarity(
        user_vector,
        faq_vectors
    )[0]

    # Find the best matching FAQ
    best_index = scores.argmax()

    # Get the highest similarity score
    best_score = float(scores[best_index])

    # Reject weak matches
    if best_score < THRESHOLD:

        return FALLBACK_MESSAGE, best_score

    # Return matching answer and score
    return faqs[best_index]["answer"], best_score
