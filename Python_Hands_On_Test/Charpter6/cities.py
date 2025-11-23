cities = {
    'new york': {
        'country': 'usa', 
        'population': '8.4 million',
        'fact': 'known as the "Big Apple"'
    },
    'paris': {
        'country': 'france', 
        'population': '2.1 million',
        'fact': 'famous for the Eiffel Tower'
    },
    'tokyo': {
        'country': 'japan', 
        'population': '14 million',
        'fact': 'the largest metropolitan area in the world'
    }
}

for city, info in cities.items():
    country = info['country']
    population = info['population']
    fact = info['fact']
    
    print(f"{city.title()} is in {country.title()}.")
    print(f"It has a population of {population}.")
    print(f"Fun fact: {fact}.")
    print()  # Print a blank line for better readability