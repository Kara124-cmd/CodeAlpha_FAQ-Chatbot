
# Day 13 - Streamlit FAQ Chatbot

import streamlit as st

from chatbotcore import get_answer


# --------------------------------
# Page configuration
# --------------------------------

st.set_page_config(
    page_title="University FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)


# --------------------------------
# Application heading
# --------------------------------

st.title("University Admission FAQ Chatbot")

st.write(
    "Welcome! Ask any question about university admission."
)


# --------------------------------
# Store chat history
# --------------------------------

if "messages" not in st.session_state:

    st.session_state["messages"] = []


# --------------------------------
# Display previous messages
# --------------------------------

for message in st.session_state["messages"]:

    with st.chat_message(message["role"]):

        st.write(message["content"])

        # Display similarity score for chatbot replies
        if message["role"] == "assistant":

            st.caption(
                f"Similarity Score: {message['score']:.2f}"
            )


# --------------------------------
# User input
# --------------------------------

user_input = st.chat_input("Type your question here...")


if user_input:

    # Save user message
    st.session_state["messages"].append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):

        st.write(user_input)

    # Get answer and similarity score
    answer, score = get_answer(user_input)

    # Save chatbot response
    st.session_state["messages"].append({
        "role": "assistant",
        "content": answer,
        "score": score
    })

    # Display chatbot response
    with st.chat_message("assistant"):

        st.write(answer)

        st.caption(
            f"Similarity Score: {score:.2f}"
        )
