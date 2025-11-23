def describe_city(city_name, country_name="USA"):
    """Display a simple description of a city."""
    description = f"{city_name.title()}, {country_name.title()}"
    return description

print(describe_city("santiago", "chile"))
print(describe_city("new york"))