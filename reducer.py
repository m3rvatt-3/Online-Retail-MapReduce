#!/usr/bin/env python
import sys

current_country = None
total_sales = 0.0

for line in sys.stdin:
    line = line.strip()
    data = line.split("\t")

    if len(data) == 2:
        country, sales = data

        if current_country != country:
            if current_country is not None:
                print("%s\t%.2f" % (current_country, total_sales))

            current_country = country
            total_sales = 0.0

        total_sales += float(sales)

if current_country is not None:
    print("%s\t%.2f" % (current_country, total_sales))
