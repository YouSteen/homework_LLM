# 🤖 Smart Librarian - AI Book Recommendation Chatbot

A sophisticated AI-powered book recommendation system that uses RAG (Retrieval Augmented Generation) with ChromaDB and OpenAI GPT to provide intelligent book suggestions based on user interests and themes.

## 🎯 Features

- **RAG-powered Recommendations**: Uses semantic search to find relevant books based on user queries
- **Tool Completion**: Automatically provides detailed book summaries after recommendations
- **Multiple Interfaces**: Both CLI and Streamlit web interface
- **Conversational AI**: Natural language interaction with context awareness
- **Vector Database**: ChromaDB with OpenAI embeddings for efficient semantic search
- **12+ Book Database**: Comprehensive collection of classic and modern literature

## 📚 Available Books

The system includes summaries for the following books:

1. **1984** - Dystopian fiction about totalitarian control
2. **The Hobbit** - Fantasy adventure with friendship themes
3. **To Kill a Mockingbird** - Story about racial injustice and moral growth
4. **The Great Gatsby** - Tragic love story set in the Roaring Twenties
5. **Pride and Prejudice** - Classic romance about love and social class
6. **The Catcher in the Rye** - Coming-of-age story about teenage alienation
7. **Lord of the Flies** - Dark allegory about human nature
8. **The Alchemist** - Philosophical novel about destiny and dreams
9. **The Little Prince** - Poetic tale about love and relationships
10. **Animal Farm** - Political allegory about totalitarianism
11. **The Kite Runner** - Story about redemption and friendship
12. **The Book Thief** - WWII story about the power of words

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

#### Option 1: Automatic Setup (Recommended)

Run the setup script:

```bash
python setup.py
```

This will automatically:

- Check Python version compatibility
- Install all required dependencies
- Create the `.env` file
- Test the system

#### Option 2: Manual Setup

1. **Install dependencies:**

   ```bash
   # Try the simple requirements first
   pip install -r requirements_simple.txt

   # If that fails, try installing packages individually
   pip install openai chromadb streamlit python-dotenv numpy pandas
   ```

2. **Set up environment variables:**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```

### Usage

#### Option 1: Command Line Interface (CLI)

Run the CLI version:

```bash
# Try the simplified version first
python cli_interface_simple.py

# Or the full version
python cli_interface.py
```

**CLI Commands:**

- Type your book requests naturally
- `books` - Show all available books
- `reset` - Clear conversation history
- `help` - Show help message
- `quit` or `exit` - Exit the application

#### Option 2: Streamlit Web Interface

Run the web interface:

```bash
# Try the simplified version first
streamlit run streamlit_app_simple.py

# Or the full version
streamlit run streamlit_app.py
```

The web interface will open in your browser at `http://localhost:8501`

## 💬 Example Queries

Try these example queries to test the system:

**Theme-based recommendations:**

- "I want a book about friendship and magic"
- "What do you recommend for someone who loves war stories?"
- "I'm interested in dystopian novels"
- "Recommend something about adventure"

**Specific book inquiries:**

- "What is 1984?"
- "Tell me about The Hobbit"
- "What's The Great Gatsby about?"

**Genre preferences:**

- "I love books about love and romance"
- "Recommend a fantasy book"
- "I want something philosophical"

## 🏗️ Architecture

### Core Components

1. **Vector Store (`vector_store.py`)**

   - ChromaDB integration with OpenAI embeddings
   - Semantic search functionality
   - Book data parsing and indexing

2. **Chatbot Engine (`chatbot.py`)**

   - OpenAI GPT integration
   - RAG implementation
   - Tool completion for detailed summaries
   - Conversation management

3. **Tool Completion (`book_summaries_dict.py`)**

   - Dictionary-based book summaries
   - Function calling integration
   - Detailed summary retrieval

4. **User Interfaces**
   - **CLI Interface (`cli_interface.py`)**: Command-line interaction
   - **Streamlit Interface (`streamlit_app.py`)**: Web-based chat interface

### Data Flow

1. **User Query** → **Semantic Search** → **Relevant Books**
2. **Context Creation** → **OpenAI GPT** → **Recommendation**
3. **Tool Call** → **Detailed Summary** → **Final Response**

## 🔧 Configuration

### Environment Variables

Create a `.env` file with:

```
OPENAI_API_KEY=your_openai_api_key_here
```

### Model Configuration

The system uses:

- **GPT Model**: `gpt-3.5-turbo` (configurable in `config.py`)
- **Embedding Model**: `text-embedding-3-small`
- **Vector Database**: ChromaDB with cosine similarity

## 📁 Project Structure

```
chatbot/
├── README.md                 # Project documentation
├── requirements.txt          # Python dependencies
├── .env                     # Environment variables (create this)
├── config.py                # Configuration settings
├── book_summaries.txt       # Book database (12+ books)
├── book_summaries_dict.py   # Tool completion dictionary
├── vector_store.py          # ChromaDB vector store
├── chatbot.py              # Main chatbot engine
├── cli_interface.py        # Command-line interface
└── streamlit_app.py        # Streamlit web interface
```

## 🧪 Testing

### Test Queries

The system has been tested with various query types:

1. **Thematic Queries:**

   - "I want a book about freedom and social control" → 1984
   - "Recommend something about friendship" → The Hobbit, The Little Prince

2. **Genre Queries:**

   - "What do you recommend if I love fantasy stories?" → The Hobbit
   - "I want a dystopian novel" → 1984, Animal Farm

3. **Specific Book Queries:**
   - "What is 1984?" → Detailed summary of 1984
   - "Tell me about The Hobbit" → Detailed summary of The Hobbit

## 🔍 How It Works

### RAG (Retrieval Augmented Generation)

1. **Query Processing**: User input is converted to embeddings
2. **Semantic Search**: ChromaDB finds most relevant books
3. **Context Creation**: Relevant book information is added to the prompt
4. **AI Generation**: GPT creates a conversational recommendation
5. **Tool Completion**: Detailed summary is automatically retrieved and added

### Tool Completion

After making a recommendation, the system automatically:

1. Extracts the recommended book title
2. Calls the `get_summary_by_title()` function
3. Retrieves the complete detailed summary
4. Appends it to the response

## 🛠️ Development

### Adding New Books

1. Add book summary to `book_summaries.txt`:

   ```
   ## Title: New Book Title
   Detailed summary here...
   ```

2. Add to `book_summaries_dict.py`:

   ```python
   "New Book Title": """Detailed summary here..."""
   ```

3. Reinitialize the vector store:
   ```python
   from vector_store import vector_store
   vector_store.initialize_vector_store()
   ```

### Customizing the System

- **Change Models**: Modify `config.py` for different OpenAI models
- **Add Features**: Extend `chatbot.py` with new capabilities
- **UI Customization**: Modify CSS in `streamlit_app.py`

## 📝 Requirements Met

✅ **Database of summaries** with 12+ books  
✅ **ChromaDB vector store** with OpenAI embeddings  
✅ **RAG implementation** for semantic search  
✅ **AI chatbot** with OpenAI GPT integration  
✅ **Tool completion** with `get_summary_by_title()`  
✅ **CLI interface** for command-line usage  
✅ **Streamlit interface** for web-based interaction  
✅ **README.md** with comprehensive documentation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational purposes. Please ensure you comply with OpenAI's usage policies when using their API.

## 🆘 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**

   - Ensure your `.env` file contains the correct API key
   - Verify the key has sufficient credits

2. **ChromaDB Issues**

   - Delete the `chroma_db` folder to reset the vector store
   - Re-run the application to reinitialize

3. **Import Errors**
   - Try the simplified setup: `python setup.py`
   - Install dependencies individually: `pip install openai chromadb streamlit python-dotenv numpy pandas`
   - Check Python version (3.8+ required)
   - Use the simplified versions (files ending with '\_simple')

### Getting Help

If you encounter issues:

1. Check the console output for error messages
2. Verify your OpenAI API key is valid
3. Ensure all dependencies are installed correctly
4. Try resetting the vector store by deleting the `chroma_db` folder

---

**Happy Reading! 📚✨**
