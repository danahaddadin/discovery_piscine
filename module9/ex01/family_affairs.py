#!/usr/bin/env python3

def find_the_redheads(family):
    
#filter():selects elements that satisfy a condition.
#filter(function, iterable(smth u want to filter)-General struc
#A lambda:small anonymous function.
#instead of : def check(x): return x > 3 , we use lambda x: x > 3 

    redheads = filter(lambda name: family[name] == "red", family)

    return list(redheads)


dupont_family = {
    "florian": "red",
    "marie": "blond",
    "virginie": "brunette",
    "david": "red",
    "franck": "red"
}

print(find_the_redheads(dupont_family))


# name represents each dictionary key.
# family[name] retrieves the hair color.
# == "red" checks whether the hair color is red.
# If the condition is true, the name is kept.
