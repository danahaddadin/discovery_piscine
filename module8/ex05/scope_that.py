#!/usr/bin/env python3

def add_one(number):
    number += 1
    print(number)

number = 5

print(number)        #outside func
add_one(number)      #inside func
print(number)        #outside func
