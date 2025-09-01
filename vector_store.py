import chromadb
from chromadb.config import Settings
import openai
from config import OPENAI_API_KEY, EMBEDDING_MODEL, CHROMA_PERSIST_DIRECTORY, COLLECTION_NAME, BOOK_SUMMARIES_FILE
import re

class BookVectorStore:
    def __init__(self):
        """Initialize the ChromaDB vector store for book summaries."""
        self.client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIRECTORY)
        self.collection = None
        self.openai_client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
    def create_embeddings(self, texts):
        """Create embeddings using OpenAI's text-embedding-3-small model."""
        try:
            response = self.openai_client.embeddings.create(
                model=EMBEDDING_MODEL,
                input=texts
            )
            return [embedding.embedding for embedding in response.data]
        except Exception as e:
            print(f"Error creating embeddings: {e}")
            return []
    
    def parse_book_summaries(self, file_path):
        """Parse the book summaries file and extract titles and summaries."""
        books = []
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                content = file.read()
                
            # Split by book sections
            book_sections = re.split(r'## Title: ', content)[1:]  # Skip the first empty section
            
            for section in book_sections:
                lines = section.strip().split('\n')
                title = lines[0].strip()
                summary = '\n'.join(lines[1:]).strip()
                
                if title and summary:
                    books.append({
                        'title': title,
                        'summary': summary,
                        'content': f"Title: {title}\nSummary: {summary}"
                    })
                    
        except Exception as e:
            print(f"Error parsing book summaries: {e}")
            
        return books
    
    def initialize_vector_store(self):
        """Initialize the vector store with book summaries."""
        try:
            # Check if collection already exists
            try:
                self.collection = self.client.get_collection(name=COLLECTION_NAME)
                print(f"Using existing collection: {COLLECTION_NAME}")
                return
            except:
                pass
            
            # Create new collection
            self.collection = self.client.create_collection(
                name=COLLECTION_NAME,
                metadata={"hnsw:space": "cosine"}
            )
            
            # Parse and load book summaries
            books = self.parse_book_summaries(BOOK_SUMMARIES_FILE)
            
            if not books:
                print("No books found to load into vector store.")
                return
            
            # Prepare data for vector store
            documents = [book['content'] for book in books]
            metadatas = [{'title': book['title'], 'summary': book['summary']} for book in books]
            ids = [f"book_{i}" for i in range(len(books))]
            
            # Create embeddings
            embeddings = self.create_embeddings(documents)
            
            if embeddings:
                # Add documents to collection
                self.collection.add(
                    documents=documents,
                    embeddings=embeddings,
                    metadatas=metadatas,
                    ids=ids
                )
                print(f"Successfully loaded {len(books)} books into vector store.")
            else:
                print("Failed to create embeddings.")
                
        except Exception as e:
            print(f"Error initializing vector store: {e}")
    
    def search_books(self, query, n_results=3):
        """Search for books based on semantic similarity."""
        try:
            if not self.collection:
                self.initialize_vector_store()
            
            # Create query embedding
            query_embeddings = self.create_embeddings([query])
            
            if not query_embeddings:
                return []
            
            # Search the collection
            results = self.collection.query(
                query_embeddings=query_embeddings,
                n_results=n_results,
                include=['metadatas', 'documents', 'distances']
            )
            
            return results
            
        except Exception as e:
            print(f"Error searching books: {e}")
            return []
    
    def get_collection_info(self):
        """Get information about the current collection."""
        if self.collection:
            count = self.collection.count()
            return f"Collection '{COLLECTION_NAME}' contains {count} books."
        else:
            return "No collection initialized."

# Global instance
vector_store = BookVectorStore()
