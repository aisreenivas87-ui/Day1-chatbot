import streamlit as st
from dotenv import load_dotenv
from llm_client import get_response

load_dotenv()

st.set_page_config(
    page_title="ShopEase Assistant",
    page_icon="🛍️",
    layout="centered"
)

st.title("🛍️ ShopEase Assistant")
st.write("Welcome! Ask me anything about shopping.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("How can I help you today?")

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            answer = get_response(prompt)
            st.markdown(answer)
            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )
        except Exception as error:
            st.error(f"Unable to get a response: {error}")
