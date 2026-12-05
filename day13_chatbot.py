
# Day 13 - Terminal FAQ Chatbot

from chatbotcore import get_answer


# --------------------------------
# Start chatbot
# --------------------------------

print("\n====================================")
print("   UNIVERSITY ADMISSION FAQ CHATBOT")
print("====================================")

print("Ask questions about university admission.")
print("Type 'exit' to stop the chatbot.")

print("------------------------------------")


# --------------------------------
# Chat loop
# --------------------------------

while True:

    # Get question from user
    user_question = input("\nYou: ").strip()

    # Check exit command BEFORE matching
    if user_question.lower() == "exit":

        print("\nChatbot: Thank you for using the FAQ Chatbot!")

        break

    # Handle empty input
    if not user_question:

        print("\nChatbot: Please enter a question.")

        continue

    # Get answer and similarity score
    answer, score = get_answer(user_question)

    # Display similarity score
    print("Similarity Score:", round(score, 2))

    # Display chatbot answer
    print("\nChatbot:", answer)
