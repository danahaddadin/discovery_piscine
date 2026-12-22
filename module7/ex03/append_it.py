#!/usr/bin/env python3
import sys

if len(sys.argv) == 1:
    print("none")
else:
    for word in sys.argv[1:]:
        position = word.find("ism")

        if position == len(word) - 3:
            continue

        print(word + "ism")
