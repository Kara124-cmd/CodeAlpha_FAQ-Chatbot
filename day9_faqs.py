
# ==========================================
# CodeAlpha - Week 2, Task 2
# Day 9: FAQ Chatbot using TF-IDF
# ==========================================

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# STEP 1: Create FAQ Dataset

faqs = [

    {
        "question": "What is the last date of admission?",
        "answer": "Please check the official university website for the latest admission deadline."
    },

    {
        "question": "How can I apply for the scholarship?",
        "answer": "You can check the university scholarship portal or contact the scholarship office."
    },

    {
        "question": "What documents are required for admission?",
        "answer": "Common documents include educational certificates, CNIC or B-Form, domicile and photographs."
    },

    {
        "question": "How can I apply for admission?",
        "answer": "Visit the official university admission portal and follow the application instructions."
    },

    {
        "question": "Who is eligible for admission?",
        "answer": "Eligibility depends on the selected degree program and its admission requirements."
    },

    {
        "question": "How can I check my admission merit list?",
        "answer": "Visit the official university website and look for the admission or merit list section."
    },

    {
        "question": "When will classes start?",
        "answer": "Please check the university academic calendar for the class starting date."
    },

    {
        "question": "Is there an entry test for admission?",
        "answer": "Entry test requirements depend on the selected program. Check the official admission advertisement."
    },

    {
        "question": "Can I apply for admission online?",
        "answer": "If online applications are available, you can apply through the official university admission portal."
    },

    {
        "question": "How can I contact the admission office?",
        "answer": "You can find the admission office contact details on the official university website."
    },

    {
        "question": "Does the university provide hostel facilities?",
        "answer": "Please contact the university administration to confirm hostel availability and eligibility."
    },

    {
        "question": "Does the university provide transport?",
        "answer": "Contact the university transport office to check available transport facilities."
    },

    {
        "question": "How many semesters are in a BS degree?",
        "answer": "A typical four-year BS degree consists of eight semesters."
    },

    {
        "question": "Can I change my department?",
        "answer": "Department changes depend on university rules, available seats and approval."
    },

    {
        "question": "How can I check my application status?",
        "answer": "Check your application status through the admission portal or contact the admission office."
    },

    {
        "question": "What is the university fee structure?",
        "answer": "Check the official university fee structure for the latest program-wise fees."
    },

    {
        "question": "Can I apply while waiting for my result?",
        "answer": "This depends on the university admission policy. Check the current admission advertisement."
    },

    {
        "question": "Where is the admission office?",
        "answer": "Please check the official university website for the admission office location."
    }

]


# STEP 2: Display FAQ Dataset Information

print("===================================")
print("       FAQ DATASET INFORMATION")
print("===================================")

print("Total FAQs:", len(faqs))


# STEP 3: Extract Questions from Dataset

faq_questions = []

for faq in faqs:
    faq_questions.append(faq["question"])


# STEP 4: Convert Questions into TF-IDF Vectors

vectorizer = TfidfVectorizer()

faq_vectors = vectorizer.fit_transform(faq_questions)


# STEP 5: Start Chatbot

print("\n===================================")
print("          FAQ CHATBOT")
print("===================================")

print("Hello! Welcome to the FAQ Chatbot.")
print("Ask me anything about university admission.")
print("Type 'exit' to close the chatbot.")


while True:

    # Get question from user
    user_question = input("\nYou: ")

    # Check exit condition
    if user_question.lower().strip() == "exit":

        print("Chatbot: Thank you for using the FAQ Chatbot!")

        break

    # STEP 6: Clean User Question

    clean_question = user_question.lower().strip()

    # STEP 7: Convert User Question into TF-IDF Vector

    user_vector = vectorizer.transform([clean_question])

    # STEP 8: Calculate Cosine Similarity

    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    # STEP 9: Find Best Matching FAQ

    best_match_index = similarity_scores.argmax()

    best_score = similarity_scores[0][best_match_index]

    # STEP 10: Display Matching Answer

    if best_score >= 0.15:

        answer = faqs[best_match_index]["answer"]

        print("\nChatbot:", answer)

        print("Similarity Score:", round(best_score, 2))

    else:

        print("\nChatbot: Sorry, I don't understand your question.")

        print("Please ask something related to university FAQs.")
