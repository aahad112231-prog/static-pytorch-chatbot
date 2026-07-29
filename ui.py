import streamlit as st
from main import ChatbotAssistant, get_stocks

# Page config
st.set_page_config(page_title="AI Chatbot", page_icon="🤖", layout="centered")

st.title("🤖 AI Chatbot")
st.caption("Ask me about programming, resources, stocks, or anything else!")

# Load chatbot once
@st.cache_resource
def load_chatbot():
    assistant = ChatbotAssistant(
        "intents.json",
        function_mappings={"stocks": get_stocks}
    )
    assistant.parse_intents()
    assistant.load_model("chatbot_model.pth", "dimensions.json")
    return assistant

assistant = load_chatbot()

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Bot response
    response = assistant.process_message(user_input)

    with st.chat_message("assistant"):
        st.markdown(response if response else "🤔 I’m not sure how to respond to that.")

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })
