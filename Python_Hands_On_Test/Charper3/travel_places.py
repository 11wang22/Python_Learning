travel_places = ['Paris', 'New York', 'Tokyo', 'Sydney', 'Cairo']
print(f"Initial travel places: {', '.join(travel_places)}")

sorted_places = sorted(travel_places)
print(f"Sorted travel places (temporary): {', '.join(sorted_places)}")
print(f"Original travel places after sorted(): {', '.join(travel_places)}")

travel_places.reverse()
print(f"Travel places after reverse(): {', '.join(travel_places)}")
travel_places.reverse()
print(f"Travel places after reversing again: {', '.join(travel_places)}")
travel_places.sort()
print(f"Travel places after sort(): {', '.join(travel_places)}")
travel_places.sort(reverse=True)
print(f"Travel places after sort(reverse=True): {', '.join(travel_places)}")
print(f"Total number of travel places: {len(travel_places)}")