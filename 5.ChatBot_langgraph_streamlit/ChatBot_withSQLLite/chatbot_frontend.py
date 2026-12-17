import streamlit as st
import time
from chatbot_backend import chatBot
from langchain_core.messages import SystemMessage, HumanMessage, BaseMessage
from langchain_core.runnables import RunnableConfig
import uuid
from chatbot_backend import retrieve_all_threads


st.set_page_config(page_title="AI Chatbot", page_icon="💬")
st.title("💬 AI Chatbot")

def generate_threadId():
    thread_id = uuid.uuid4()
    return thread_id

def reset_chat():
    thread_id = generate_threadId()
    st.session_state['thread_id']= thread_id
    add_thread(st.session_state['thread_id'])
    st.session_state.messages = []

def add_thread(thread_id_str :str):
    if thread_id_str not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id_str)

def load_conversation(thread_id):
    state = chatBot.get_state(RunnableConfig(configurable={"thread_id": thread_id}))
    return state.values.get("messages", [])


# 1. Initialize chat history and conversation thread in session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]


if 'thread_id' not in st.session_state:
    st.session_state["thread_id"] = generate_threadId()


if 'chat_threads' not in st.session_state:
    st.session_state["chat_threads"] = retrieve_all_threads()
    add_thread(st.session_state['thread_id'])

config = RunnableConfig(configurable={"thread_id": st.session_state['thread_id']})


# 2. Side Bar Components 

st.sidebar.title("Langraph Chatbot")
if st.sidebar.button("New chat"):
    reset_chat()
st.sidebar.button("My Old Conversation")
for thread_id in st.session_state['chat_threads'][::-1]:
    if st.sidebar.button(str(thread_id)):
        st.session_state['thread_id'] = thread_id
        messages = load_conversation(thread_id)
        if not messages:
            st.session_state.messages = []
        else:
            temp_message = []
            for msg in messages:
                if isinstance(msg, HumanMessage):
                    role='user'
                else:
                    role = 'assistant'
                temp_message.append({'role':role, 'content':msg.content})
            st.session_state.messages = temp_message

# 3. Display existing chat messages on app rerun

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Helper function to simulate streaming response
def generate_response(prompt: str):
    response = chatBot.invoke({'messages': [HumanMessage(content=prompt)]}, config=config)
    for word in response['messages'][-1].content:
        yield word
        time.sleep(0.05)


# 4. Accept user input

if prompt := st.chat_input("Type your message here..."):
    # Add user message to chat history and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate and stream assistant response
    with st.chat_message("assistant"):
        streamed_response = st.write_stream(generate_response(prompt))

    # Normalize Streamlit's response type for chat-history storage.
    if isinstance(streamed_response, str):
        full_response = streamed_response
    else:
        full_response = "".join(str(part) for part in streamed_response)

    # Save assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})