import streamlit as st
from chatbot_simple import chatbot
import time

# Page configuration
st.set_page_config(
    page_title="Smart Librarian - AI Book Recommendations",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .assistant-message {
        background-color: #f3e5f5;
        border-left: 4px solid #9c27b0;
    }
    .stButton > button {
        width: 100%;
        border-radius: 0.5rem;
        font-weight: bold;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

def initialize_session_state():
    """Initialize session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "chatbot" not in st.session_state:
        st.session_state.chatbot = chatbot

def display_welcome():
    """Display welcome message and instructions."""
    st.markdown('<h1 class="main-header">🤖 Smart Librarian</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: center; color: #666;">AI Book Recommendation Assistant</h3>', unsafe_allow_html=True)
    
    st.markdown("""
    <div style="text-align: center; margin: 2rem 0;">
        <p style="font-size: 1.1rem; color: #555;">
            Welcome! I'm your AI librarian assistant. I can help you find books based on your interests, themes, or specific requests.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Example queries
    st.markdown("### 💡 Example Queries:")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - I want a book about friendship and magic
        - What do you recommend for someone who loves war stories?
        - I'm interested in dystopian novels
        """)
    
    with col2:
        st.markdown("""
        - What is 1984?
        - Recommend something about adventure
        - I love books about love and romance
        """)

def display_available_books():
    """Display available books in the sidebar."""
    st.sidebar.markdown("### 📚 Available Books")
    
    books = st.session_state.chatbot.get_available_books()
    if books:
        for i, book in enumerate(books, 1):
            st.sidebar.markdown(f"**{i}.** {book}")
    else:
        st.sidebar.markdown("No books available in the database.")

def display_chat_history():
    """Display the chat history."""
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

def get_chatbot_response(user_input):
    """Get response from chatbot with loading animation."""
    with st.spinner("🤖 Thinking..."):
        response = st.session_state.chatbot.get_chat_response(user_input)
        return response

def main():
    """Main Streamlit application."""
    initialize_session_state()
    
    # Sidebar
    st.sidebar.markdown("## 🎛️ Controls")
    
    # Reset conversation button
    if st.sidebar.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chatbot.reset_conversation()
        st.rerun()
    
    st.sidebar.markdown("---")
    
    # Display available books
    display_available_books()
    
    # Always show title and subtitle at the top
    st.markdown('<h1 class="main-header">🤖 Smart Librarian</h1>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align: center; color: #666;">AI Book Recommendation Assistant</h3>', unsafe_allow_html=True)

    # Main content
    if not st.session_state.messages:
        # Show welcome and example queries if no chat yet
        st.markdown("""
        <div style="text-align: center; margin: 2rem 0;">
            <p style="font-size: 1.1rem; color: #555;">
                Welcome! I'm your AI librarian assistant. I can help you find books based on your interests, themes, or specific requests.
            </p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### 💡 Example Queries:")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            - I want a book about friendship and magic
            - What do you recommend for someone who loves war stories?
            - I'm interested in dystopian novels
            """)
        with col2:
            st.markdown("""
            - What is 1984?
            - Recommend something about adventure
            - I love books about love and romance
            """)

    # Display chat history
    display_chat_history()
    
    # Chat input
    if prompt := st.chat_input("Ask me about books..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get and display assistant response
        with st.chat_message("assistant"):
            response = get_chatbot_response(prompt)
            st.markdown(response)
        
        # Add assistant message to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})

if __name__ == "__main__":
    main()
