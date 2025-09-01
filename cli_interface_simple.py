import sys
from chatbot_simple import chatbot

def print_welcome():
    """Print welcome message and instructions."""
    print("=" * 60)
    print("🤖 SMART LIBRARIAN - AI Book Recommendation Chatbot")
    print("=" * 60)
    print("Welcome! I'm your AI librarian assistant.")
    print("I can help you find books based on your interests, themes, or specific requests.")
    print("\nExample queries:")
    print("- I want a book about friendship and magic")
    print("- What do you recommend for someone who loves war stories?")
    print("- I'm interested in dystopian novels")
    print("- What is 1984?")
    print("\nCommands:")
    print("- Type 'quit' or 'exit' to end the conversation")
    print("- Type 'reset' to clear conversation history")
    print("- Type 'books' to see all available books")
    print("- Type 'help' to see this message again")
    print("=" * 60)

def print_available_books():
    """Print all available books."""
    books = chatbot.get_available_books()
    if books:
        print("\n📚 Available Books:")
        print("-" * 30)
        for i, book in enumerate(books, 1):
            print(f"{i}. {book}")
    else:
        print("No books available in the database.")

def main():
    """Main CLI interface."""
    print_welcome()
    
    while True:
        try:
            # Get user input
            user_input = input("\n💬 You: ").strip()
            
            # Handle special commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Thank you for using Smart Librarian! Goodbye!")
                break
            elif user_input.lower() == 'reset':
                response = chatbot.reset_conversation()
                print(f"\n🤖 Assistant: {response}")
                continue
            elif user_input.lower() == 'books':
                print_available_books()
                continue
            elif user_input.lower() == 'help':
                print_welcome()
                continue
            elif not user_input:
                print("Please enter a message or command.")
                continue
            
            # Get response from chatbot
            print("\n🤖 Assistant: ", end="")
            response = chatbot.get_chat_response(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye! Thanks for using Smart Librarian!")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            print("Please try again or type 'help' for assistance.")

if __name__ == "__main__":
    main()
