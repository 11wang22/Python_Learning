favorite_places = {
    'alice': ['paris', 'new york', 'tokyo'],
    'bob': ['london', 'berlin'],
    'carol': ['sydney', 'melbourne', 'brisbane'],
    'dave': ['rome', 'madrid'],
}

for name, places in favorite_places.items():
    print(f"{name.title()}'s favorite places are:")
    for place in places:
        print(f"- {place.title()}")
    print()  # Add a blank line for better readability
    
