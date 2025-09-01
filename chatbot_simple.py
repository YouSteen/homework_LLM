import openai
from config import OPENAI_API_KEY, OPENAI_MODEL, SYSTEM_PROMPT
from vector_store import vector_store
from book_summaries_dict import get_summary_by_title
import json

class SmartLibrarianChatbot:
    def __init__(self):
        """Initialize the Smart Librarian chatbot."""
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)
        self.conversation_history = []
        self.vector_store = vector_store
        
        # Initialize vector store
        self.vector_store.initialize_vector_store()
        
        # Define the tool for getting detailed summaries
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "get_summary_by_title",
                    "description": "Get the complete detailed summary for a specific book title",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "title": {
                                "type": "string",
                                "description": "The exact title of the book to get the summary for"
                            }
                        },
                        "required": ["title"]
                    }
                }
            }
        ]
    
    def search_relevant_books(self, user_query):
        """Search for relevant books using RAG."""
        try:
            results = self.vector_store.search_books(user_query, n_results=3)
            
            if results and 'metadatas' in results and results['metadatas']:
                relevant_books = []
                for i, metadata in enumerate(results['metadatas']):
                    if metadata:
                        relevant_books.append({
                            'title': metadata[0]['title'],
                            'summary': metadata[0]['summary'],
                            'relevance_score': 1 - results['distances'][0][i] if 'distances' in results else 0.8
                        })
                return relevant_books
            else:
                return []
                
        except Exception as e:
            print(f"Error searching books: {e}")
            return []
    
    def create_context_prompt(self, user_query, relevant_books):
        """Create a context-aware prompt with relevant book information."""
        if not relevant_books:
            return f"User query: {user_query}\n\nNo relevant books found in the database."
        
        context = f"User query: {user_query}\n\nRelevant books from our database:\n"
        
        for i, book in enumerate(relevant_books, 1):
            context += f"{i}. Title: {book['title']}\n"
            context += f"   Summary: {book['summary'][:200]}...\n"
            context += f"   Relevance Score: {book['relevance_score']:.2f}\n\n"
        
        return context
    
    def get_chat_response(self, user_query):
        """Get a response from the chatbot using RAG and tool completion."""
        try:
            # Search for relevant books
            relevant_books = self.search_relevant_books(user_query)
            
            # Create context-aware prompt
            context_prompt = self.create_context_prompt(user_query, relevant_books)
            
            # Prepare messages
            messages = [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": context_prompt}
            ]
            
            # Add conversation history
            messages.extend(self.conversation_history)
            
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                tools=self.tools,
                tool_choice="auto"
            )
            
            response_message = response.choices[0].message
            
            # Handle tool calls if any
            if response_message.tool_calls:
                # Get the recommended book title from the response
                assistant_message = response_message.content or ""
                
                # Extract book title from the response (simple approach)
                for tool_call in response_message.tool_calls:
                    if tool_call.function.name == "get_summary_by_title":
                        try:
                            arguments = json.loads(tool_call.function.arguments)
                            book_title = arguments.get("title", "")
                            
                            if book_title:
                                # Get detailed summary
                                detailed_summary = get_summary_by_title(book_title)
                                
                                # Create final response with detailed summary
                                final_response = f"{assistant_message}\n\n📚 **Detailed Summary of '{book_title}':**\n\n{detailed_summary}"
                                
                                # Add to conversation history
                                self.conversation_history.append({"role": "user", "content": user_query})
                                self.conversation_history.append({"role": "assistant", "content": final_response})
                                
                                return final_response
                                
                        except json.JSONDecodeError:
                            print("Error parsing tool call arguments")
            
            # If no tool calls, return the regular response
            final_response = response_message.content or "I'm sorry, I couldn't generate a response."
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": user_query})
            self.conversation_history.append({"role": "assistant", "content": final_response})
            
            return final_response
            
        except Exception as e:
            print(f"Error getting chat response: {e}")
            return "I'm sorry, I encountered an error while processing your request. Please try again."
    
    def reset_conversation(self):
        """Reset the conversation history."""
        self.conversation_history = []
        return "Conversation history has been reset."
    
    def get_available_books(self):
        """Get a list of all available books."""
        try:
            if self.vector_store.collection:
                results = self.vector_store.collection.get()
                if 'metadatas' in results and results['metadatas']:
                    books = []
                    for metadata in results['metadatas']:
                        if metadata:
                            books.append(metadata['title'])
                    return books
            return []
        except Exception as e:
            print(f"Error getting available books: {e}")
            return []

# Global chatbot instance
chatbot = SmartLibrarianChatbot()
