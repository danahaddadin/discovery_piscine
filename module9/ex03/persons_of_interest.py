#!/usr/bin/env python3

def famous_births(people):
    sorted_people = sorted(
        people.items(),
        key=lambda item: item[1]["date_of_birth"]
    )

    for person_id, details in sorted_people:
        print(
            details["name"] +
            " is a great scientist born in " +
            details["date_of_birth"] + "."
        )


women_scientists = {
    "ada": {
        "name": "Ada Lovelace",
        "date_of_birth": "1815"
    },
    "cecilia": {
        "name": "Cecila Payne",
        "date_of_birth": "1900"
    },
    "lise": {
        "name": "Lise Meitner",
        "date_of_birth": "1878"
    },
    "grace": {
        "name": "Grace Hopper",
        "date_of_birth": "1906"
    }
}

famous_births(women_scientists)

#it combines nested dictionaries and sorting.
#sorted() : sorts elements and returns a new sorted list.
#dictionary.items(): Gets each key and its nested dictionary
#sorted(): Sorts the entries
#key=	Specifies what should determine the sorting
#item[0]: The outer dictionary key
#item[1]: The inner dictionary
#"item[1][""date_of_birth""]" : The birth date
