import streamlit as st
import chatbot_backend  # Importing backend logic

# --- Page Config ---
st.set_page_config(page_title="Chat with URLs", page_icon="🤖")
st.title("🤖 Chat with any Website")

# --- Sidebar: Configuration ---
with st.sidebar:
    st.header("Settings")

    st.subheader("Target URLs")
    url_input = st.text_area(
        "Enter URLs (one per line):", 
        height=150,
        placeholder="https://example.com\nhttps://another-site.com"
    )
    
    process_btn = st.button("Process URLs")

# --- Session State Initialization ---
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

# --- Process URLs ---
if process_btn:
    if not url_input:
        st.error("Please provide at least one URL.")
    else:
        try:
            with st.spinner("Loading content and building knowledge base..."):
                urls_list = [u.strip() for u in url_input.split("\n") if u.strip()]
                
                # Call backend WITHOUT API key
                vectorstore = chatbot_backend.create_knowledge_base(urls_list)
                
                st.session_state.vectorstore = vectorstore
            
            st.success("Knowledge Base Created! You can now ask questions.")
        except Exception as e:
            st.error(f"An error occurred: {e}")

# --- Chat UI ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question about the content..."):
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if st.session_state.vectorstore is None:
        st.warning("Please process some URLs first!")
    else:
        with st.chat_message("assistant"):
            message_placeholder = st.empty()

            try:
                # backend uses .env key internally
                answer = chatbot_backend.get_answer(
                    st.session_state.vectorstore,
                    prompt
                )
                message_placeholder.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

            except Exception as e:
                st.error(f"Error during generation: {e}")
