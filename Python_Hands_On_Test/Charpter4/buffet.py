foods = ('pizza', 'burger', 'sushi', 'pasta', 'salad')
for food in foods:
    print(f"I like {food}.")

# foods[2] = 'ramen'  # This will raise a TypeError because tuples are immutable
foods = ('ramen', 'steak', 'tacos', 'pasta', 'salad')
for food in foods:
    print(f"I now like {food}.")
