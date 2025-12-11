import streamlit as st
import ollama
import base64
import os


def get_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


# Correct path
current_dir = os.path.dirname(os.path.abspath(__file__))
img_path = os.path.join(current_dir, "background.jpg")


# Only load image if file exists
bin_str = ""
if os.path.exists(img_path):
    bin_str = get_base64(img_path)
else:
    st.warning(f"⚠️ background.png NOT FOUND at: {img_path}")


st.set_page_config(page_title="Mental Health Chatbot")


# Background apply only if file found
if bin_str:
    st.markdown(
        f"""
        <style>
            .stApp {{
                background-image: url("data:image/png;base64,{bin_str}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
            }}
        </style>
        """,
        unsafe_allow_html=True
    )


st.session_state.setdefault('conversation_history', [])


def generate_response(user_input):
    st.session_state['conversation_history'].append({"role": "user", "content": user_input})

    response = ollama.chat(model="llama3.1:8b", messages=st.session_state['conversation_history'])
    ai_response = response['message']['content']

    st.session_state['conversation_history'].append({"role": "assistant", "content": ai_response})
    return ai_response


def generate_affirmation():
    prompt = "Provide a positive affirmation to encourage someone who is feeling stressed or overwhelmed."
    response = ollama.chat(model="llama3.1", messages=st.session_state['conversation_history'])
    return response["message"]["content"]


def generate_meditation_guide():
    prompt = "Provide a 5-minute guided meditation script to help someone relax and reduce stress."
    response = ollama.chat(model="llama3.1", messages=st.session_state['conversation_history'])
    return response["message"]["content"]


st.title("Mental Health Support Agent")


for msg in st.session_state['conversation_history']:
    role = "You" if msg['role'] == "user" else "AI"
    st.markdown(f"**{role}:** {msg['content']}")


user_message = st.text_input("How can I help you today?")


if user_message:
    with st.spinner("Thinking....."):
        ai_response = generate_response(user_message)
        st.markdown(f"**AI:** {ai_response}")


col1, col2 = st.columns(2)

with col1:
    if st.button("Give me a positive Affirmation"):
        affirmation = generate_affirmation()
        st.markdown(f"**Affirmation:** {affirmation}")

with col2:
    if st.button("Give me a guided meditation"):
        meditation_guide = generate_meditation_guide()
        st.markdown(f"**Guided Meditation:** {meditation_guide}")
