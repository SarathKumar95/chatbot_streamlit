import streamlit as st
from openai import OpenAI


# setup client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=st.secrets["OPENROUTER_API_KEY"],  # safer than hardcoding
)

st.title("Echo Bot")

# init chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]) :
        st.markdown(message["content"])

with st.chat_message("assistant", avatar="🤖"):
    st.markdown("Hello, how are you?")


prompt = st.chat_input("What do you want to say?")

if prompt:
     # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="🧑"):
        st.markdown(prompt)

    # Show assistant response
    with st.chat_message("assistant", avatar="🤖"):
        message_placeholder = st.empty()
        full_response = ""

        # Stream response
        stream = client.chat.completions.create(
            model="deepseek/deepseek-r1:free",
            messages=st.session_state.messages,
            stream=True,
            extra_headers={
                "HTTP-Referer": "http://localhost:8501",  # or your deployed URL
                "X-Title": "Streamlit DeepSeek Bot",
            },
        )

        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            full_response += delta
            message_placeholder.markdown(full_response + "▌")  # typing effect

        message_placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": full_response})
    