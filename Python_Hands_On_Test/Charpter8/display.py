def display_message():
    """Display a simple message."""
    print("Hello from display_message function!")
display_message()

def favorite_book(title):
    """Display a message about someone's favorite book."""
    print(f"One of my favorite books is <<{title.title()}>>.")
favorite_book('alice in wonderland')