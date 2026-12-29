
import streamlit as st

from chatbot import find_best_match


# ==================================
# 1. PAGE CONFIGURATION
# ==================================

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)


# ==================================
# 2. CUSTOM DESIGN
# ==================================

st.title("🎓 College FAQ Chatbot")

st.caption(
    "Your AI-powered college helpdesk. "
    "Ask questions and get instant answers."
)

st.divider()


# ==================================
# 3. SIDEBAR
# ==================================

with st.sidebar:

    st.header("🎓 College Helpdesk")

    st.write(
        "Welcome! I'm your FAQ assistant. "
        "Ask me anything about college services."
    )

    st.divider()

    st.subheader("💡 Sample Questions")

    st.write("• What are college working hours?")
    st.write("• How can I apply for admission?")
    st.write("• What documents are required?")
    st.write("• Are scholarships available?")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.rerun()

    st.caption("Powered by Python, NLTK and Scikit-learn")


# ==================================
# 4. INITIALIZE CHAT HISTORY
# ==================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ==================================
# 5. DISPLAY PREVIOUS MESSAGES
# ==================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":
            st.caption(
                f"Similarity score: {message['score']:.3f}"
            )


# ==================================
# 6. USER INPUT
# ==================================

user_question = st.chat_input(
    "Ask your college-related question..."
)


# ==================================
# 7. PROCESS USER QUESTION
# ==================================

if user_question:

    # Display user message
    with st.chat_message("user"):

        st.markdown(user_question)

    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    # Find matching FAQ
    matched_faq, score = find_best_match(user_question)

    # Generate response
    if matched_faq:

        answer = matched_faq["answer"]

    else:

        answer = (
            "Sorry, I couldn't find a relevant answer. "
            "Please try asking another college-related question."
        )

    # Display chatbot response
    with st.chat_message("assistant"):

        st.markdown(answer)

        st.caption(
            f"Similarity score: {float(score):.3f}"
        )

    # Save response in chat history
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "score": float(score)
    })
