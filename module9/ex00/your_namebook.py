#!/usr/bin/env python3

def array_of_names(persons):                          #receives a dictionary containing first & last names.
    names = []

    for first_name, last_name in persons.items():     #items():gives you both the key and value.
        full_name = first_name.capitalize() + " " + last_name.capitalize()
        names.append(full_name)                       #append:To add each full name to the list.

    return names


persons = {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

print(array_of_names(persons))
