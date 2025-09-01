# Smart Librarian - AI Book Recommendation System

An AI-powered book recommendation chatbot that uses semantic search and OpenAI GPT to suggest books based on user interests and themes.

## What It Does

- Finds relevant books using semantic search through a database of book summaries
- Provides intelligent recommendations based on user queries
- Automatically gives detailed book summaries after recommendations
- Works through both command line and web interfaces
- Uses ChromaDB for efficient book searching

## Available Books

The system includes summaries for these books:

1. 1984 - Dystopian fiction about totalitarian control
2. The Hobbit - Fantasy adventure with friendship themes
3. To Kill a Mockingbird - Story about racial injustice and moral growth
4. The Great Gatsby - Tragic love story set in the Roaring Twenties
5. Pride and Prejudice - Classic romance about love and social class
6. The Catcher in the Rye - Coming-of-age story about teenage alienation
7. Lord of the Flies - Dark allegory about human nature
8. The Alchemist - Philosophical novel about destiny and dreams
9. The Little Prince - Poetic tale about love and relationships
10. Animal Farm - Political allegory about totalitarianism
11. The Kite Runner - Story about redemption and friendship
12. The Book Thief - WWII story about the power of words

## Getting Started

### Requirements

- Python 3.8 or higher
- OpenAI API key

### Setup

#### Quick Setup

Run the setup script:

```bash
python setup.py
```

This will install dependencies and create the necessary configuration files.

#### Manual Setup

1. Install required packages:

```bash
pip install -r requirements_simple.txt
```

2. Create a `.env` file in the project root:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Copy the `.env.example` file and fill in your actual API key.

### Running the Application

#### Command Line Interface

```bash
python cli_interface_simple.py
```

Available commands:

- Type your book requests naturally
- `books` - Show all available books
- `reset` - Clear conversation history
- `help` - Show help message
- `quit` or `exit` - Exit the application

#### Web Interface

```bash
streamlit run streamlit_app_simple.py
```

The web interface will open in your browser at `http://localhost:8501`

## Example Queries

Try these to test the system:

**Theme-based requests:**

- "I want a book about friendship and magic"
- "What do you recommend for someone who loves war stories?"
- "I'm interested in dystopian novels"
- "Recommend something about adventure"

**Specific book questions:**

- "What is 1984 about?"
- "Tell me about The Hobbit"
- "What's The Great Gatsby about?"

**Genre preferences:**

- "I love books about love and romance"
- "Recommend a fantasy book"
- "I want something philosophical"

## How It Works

The system uses a technique called RAG (Retrieval Augmented Generation):

1. Your query gets converted to a mathematical representation
2. The system searches through book summaries to find the most relevant ones
3. Relevant book information gets added to your question
4. OpenAI's AI creates a conversational recommendation
5. The system automatically retrieves and adds a detailed summary

## Project Structure

```
chatbot/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── .env                     # Environment variables (create this)
├── config.py                # Configuration settings
├── book_summaries.txt       # Book database
├── book_summaries_dict.py   # Book summaries dictionary
├── vector_store.py          # ChromaDB vector store
├── chatbot.py              # Main chatbot engine
├── cli_interface.py        # Command-line interface
└── streamlit_app.py        # Streamlit web interface
```

## Adding New Books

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

## Configuration

The system uses:

- GPT Model: `gpt-4.1-mini` (configurable in `config.py`)
- Embedding Model: `text-embedding-3-small`
- Vector Database: ChromaDB with cosine similarity

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**

   - Make sure your `.env` file contains the correct API key
   - Check that the key has sufficient credits

2. **ChromaDB Issues**

   - Delete the `chroma_db` folder to reset the vector store
   - Re-run the application to reinitialize

3. **Import Errors**
   - Try the simplified setup: `python setup.py`
   - Install dependencies individually: `pip install openai chromadb streamlit python-dotenv numpy pandas`
   - Check Python version (3.8+ required)
   - Use the simplified versions (files ending with '\_simple')

### Getting Help

If you run into problems:

1. Check the console output for error messages
2. Verify your OpenAI API key is valid
3. Make sure all dependencies are installed correctly
4. Try resetting the vector store by deleting the `chroma_db` folder

## Requirements Met

- Database of summaries with 12+ books
- ChromaDB vector store with OpenAI embeddings
- RAG implementation for semantic search
- AI chatbot with OpenAI GPT integration
- Tool completion with `get_summary_by_title()`
- CLI interface for command-line usage
- Streamlit interface for web-based interaction
- Comprehensive documentation

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Please ensure you comply with OpenAI's usage policies when using their API.
