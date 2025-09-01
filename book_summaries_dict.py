# Dictionary containing book summaries for tool completion
book_summaries_dict = {
    "1984": """A dystopian story about a totalitarian society controlled by surveillance, propaganda, and thought police. Winston Smith, the protagonist, secretly rebels against the system in search of truth and freedom. The novel explores themes of government control, manipulation of truth, and the human spirit's resistance to oppression. Set in a world where "Big Brother is watching you," it serves as a powerful warning about the dangers of totalitarianism and the importance of individual freedom.""",
    
    "The Hobbit": """A fantasy adventure about Bilbo Baggins, a hobbit who embarks on an unexpected journey with thirteen dwarves and a wizard. The story follows their quest to reclaim the Lonely Mountain from the dragon Smaug. Throughout the journey, Bilbo discovers courage he never knew he had, forms deep friendships, and finds a magical ring that will later become central to The Lord of the Rings. The tale is filled with fantastic creatures, unexpected allies, and moments of both humor and tension, ultimately exploring themes of friendship, adventure, and personal growth.""",
    
    "To Kill a Mockingbird": """A powerful story about racial injustice and moral growth in the American South during the 1930s. Scout Finch, a young girl, narrates the story of her father Atticus defending a black man falsely accused of a serious crime. The novel explores themes of racism, justice, and the loss of innocence as Scout learns about the complexities of human nature and the importance of standing up for what's right, even when it's difficult.""",
    
    "The Great Gatsby": """A tragic love story set in the Roaring Twenties, following Jay Gatsby's obsessive pursuit of the beautiful Daisy Buchanan. The novel explores the American Dream, wealth, and the emptiness of materialism through the eyes of narrator Nick Carraway. Gatsby's lavish parties and mysterious past hide a deep longing for a love that may never be attainable, ultimately leading to tragedy and revealing the dark side of the Jazz Age.""",
    
    "Pride and Prejudice": """A classic romance about Elizabeth Bennet and Mr. Darcy, whose initial dislike for each other gradually transforms into love. Set in early 19th century England, the novel explores themes of marriage, social class, and personal growth. Through witty dialogue and social commentary, Jane Austen examines the importance of looking beyond first impressions and the value of true character over wealth and status.""",
    
    "The Catcher in the Rye": """A coming-of-age story about Holden Caulfield, a troubled teenager who wanders New York City after being expelled from prep school. The novel explores themes of alienation, identity, and the transition from childhood to adulthood. Holden's cynical view of the adult world and his desire to protect innocence make this a powerful exploration of teenage angst and the search for authenticity in a world he finds phony.""",
    
    "Lord of the Flies": """A dark allegory about human nature, following a group of British schoolboys stranded on a deserted island. As they attempt to govern themselves, their civilized behavior gradually breaks down into savagery and violence. The novel explores themes of civilization versus savagery, the loss of innocence, and the inherent darkness in human nature when social structures are removed.""",
    
    "The Alchemist": """A philosophical novel about Santiago, a young shepherd who dreams of finding a worldly treasure. His journey takes him from Spain to Egypt, where he learns about following his dreams and listening to his heart. The story explores themes of destiny, personal legend, and the importance of pursuing one's dreams despite obstacles. It's a tale of self-discovery and the universal language of the world.""",
    
    "The Little Prince": """A poetic tale about a young prince who visits various planets, including Earth, and learns about love, loss, and the meaning of life. Through his encounters with different characters, the prince discovers the importance of relationships and the value of seeing with the heart rather than just the eyes. The story explores themes of innocence, friendship, and the true nature of love and responsibility.""",
    
    "Animal Farm": """A political allegory about a group of farm animals who overthrow their human farmer and establish their own society. Initially promising equality and freedom, the revolution gradually becomes corrupted as the pigs, led by Napoleon, become increasingly authoritarian. The novel serves as a critique of totalitarianism and the corruption of revolutionary ideals, using animal characters to explore complex political themes.""",
    
    "The Kite Runner": """A powerful story about redemption and friendship set against the backdrop of Afghanistan's turbulent history. Amir, the narrator, must confront his past mistakes and find redemption for betraying his childhood friend Hassan. The novel explores themes of guilt, redemption, father-son relationships, and the impact of political upheaval on personal lives, spanning from the fall of Afghanistan's monarchy through the Taliban regime.""",
    
    "The Book Thief": """A unique perspective on World War II, narrated by Death and following Liesel Meminger, a young girl living with foster parents in Nazi Germany. Liesel's love for books and reading becomes her refuge from the horrors of war, while her foster family secretly shelters a Jewish man. The novel explores themes of the power of words, the resilience of the human spirit, and the capacity for both cruelty and kindness during dark times."""
}

def get_summary_by_title(title: str) -> str:
    """
    Search for the title and return the complete summary.
    
    Args:
        title (str): The exact title of the book
        
    Returns:
        str: The complete summary of the book, or a message if not found
    """
    if title in book_summaries_dict:
        return book_summaries_dict[title]
    else:
        return f"Sorry, I couldn't find a summary for '{title}'. Please check the spelling or try a different book title."
