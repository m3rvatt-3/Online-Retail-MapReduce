#!/usr/bin/env python
import sys

for line in sys.stdin:
    line = line.rstrip("\r\n")
    data = line.split("\t")

    if len(data) == 8:
        try:
            quantity = int(data[3])
            price = float(data[5])
            country = data[7].strip()

            if quantity > 0 and price > 0 and country:
                sales = quantity * price
                print("%s\t%.2f" % (country, sales))

        except ValueError:
            continue
