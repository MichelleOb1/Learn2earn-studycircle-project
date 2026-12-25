 # Day 15: For Loops and Accumulators


topics = ["Variables", "Conditionals", "For Loops"]

durations = [20, 30, 40]


# 1. Display each topic

print("Topics Covered:")

for top in topics:

    print("-", top)


# 2. Calculate total minutes using an accumulator

total = 0

for minutes in durations:
    total += minutes


    print("\nTotal Minutes:", total)
