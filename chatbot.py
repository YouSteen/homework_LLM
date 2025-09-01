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
    
    def _sanitize_response(self, text):
        """Remove surrogate characters and ensure valid UTF-8 for display."""
        if isinstance(text, str):
            # Remove surrogates (invalid unicode for utf-8)
            return text.encode('utf-8', 'replace').decode('utf-8', 'replace')
        return text

    def get_chat_response(self, user_query):
        """Get a response from the chatbot using RAG and tool completion."""
        try:
            # Search for relevant books
            relevant_books = self.search_relevant_books(user_query)
            print(f"[DEBUG] Relevant books for query '{user_query}': {[b['title'] for b in relevant_books]}")

            # If no relevant books, inform the user
            if not relevant_books:
                no_books_msg = f"Sorry, I couldn't find any relevant books for your request. Please try a different topic or keyword."
                self.conversation_history.append({"role": "user", "content": self._sanitize_response(user_query)})
                self.conversation_history.append({"role": "assistant", "content": self._sanitize_response(no_books_msg)})
                return self._sanitize_response(no_books_msg)

            # Create context-aware prompt with explicit instruction
            context_prompt = self.create_context_prompt(user_query, relevant_books)
            context_prompt += "\n\nPlease recommend a book from the list above that best matches the user's request. Do not always recommend the same book."

            # Prepare messages
            messages = [
                {"role": "system", "content": self._sanitize_response(SYSTEM_PROMPT)},
                {"role": "user", "content": self._sanitize_response(context_prompt)}
            ]

            # Add conversation history
            # Sanitize conversation history
            messages.extend({"role": m["role"], "content": self._sanitize_response(m["content"])} for m in self.conversation_history)

            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                tools=self.tools,
                tool_choice="auto"
            )

            # Aggressively remove surrogates from OpenAI response before further processing
            response_message = response.choices[0].message
            if hasattr(response_message, 'content') and isinstance(response_message.content, str):
                # Remove surrogate codepoints (U+D800 to U+DFFF)
                response_message.content = response_message.content.encode('utf-16', 'surrogatepass').decode('utf-16', 'ignore')

            # Handle tool calls if any
            if response_message.tool_calls:
                # Get the recommended book title from the response
                assistant_message = response_message.content or ""

                # Build a set of relevant book titles (case-insensitive)
                relevant_titles = {book['title'].strip().lower() for book in relevant_books}
                top_book = relevant_books[0]['title'] if relevant_books else None

                # Extract book title from the response (simple approach)
                for tool_call in response_message.tool_calls:
                    if tool_call.function.name == "get_summary_by_title":
                        try:
                            arguments = json.loads(tool_call.function.arguments)
                            book_title = arguments.get("title", "")

                            # Only allow summaries for books in the relevant list
                            if book_title and book_title.strip().lower() in relevant_titles:
                                summary_title = book_title
                            else:
                                # If not in relevant list, use the top match
                                summary_title = top_book

                            if summary_title:
                                detailed_summary = get_summary_by_title(summary_title)
                                final_response = f"{assistant_message}\n\n\ud83d\udcda **Detailed Summary of '{summary_title}':**\n\n{detailed_summary}"
                                self.conversation_history.append({"role": "user", "content": self._sanitize_response(user_query)})
                                self.conversation_history.append({"role": "assistant", "content": self._sanitize_response(final_response)})
                                return self._sanitize_response(final_response)

                        except json.JSONDecodeError:
                            print("Error parsing tool call arguments")

            # If no tool calls, return the regular response
            final_response = response_message.content or "I'm sorry, I couldn't generate a response."

            # Sanitize before adding to history and returning
            self.conversation_history.append({"role": "user", "content": self._sanitize_response(user_query)})
            self.conversation_history.append({"role": "assistant", "content": self._sanitize_response(final_response)})

            return self._sanitize_response(final_response)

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
