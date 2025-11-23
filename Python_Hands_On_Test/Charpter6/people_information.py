people_information1 = {
    "first_name": "John",
    "last_name": "Doe",
    "age": 30,
    "city": "New York"
}

for key, value in people_information1.items():
    print(f"{key}: {value}")
# This code defines a dictionary containing personal information

people_information2 = {
    "first_name": "Jane",
    "last_name": "Smith",
    "age": 25,
    "city": "Los Angeles"
}

people = [people_information1, people_information2]
for person in people:
    for key, value in person.items():
        print(f"{key}: {value}")
    