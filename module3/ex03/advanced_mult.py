#!/usr/bin/env python3
Table=0
while Table <= 10:
    Mult = 0
    print("Table of", Table, ":", end=" ")

    while Mult <= 10:
        result = Table * Mult
        print(result, end=" ")
        Mult = Mult + 1

    print()
    Table = Table + 1
