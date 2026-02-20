# Day 8 - Read Jobs File

with open("jobs.txt", "r") as file:

    print("\n--- Saved Jobs ---\n")

    for line in file:

        line = line.strip()

        if line == "":
            continue   # skip empty lines

        data = line.split("|")

        name = data[0]
        address = data[1]
        material = data[2]
        profit = data[3]

        print(f"Customer: {name}")
        print(f"Address: {address}")
        print(f"Material: {material}")
        print(f"Profit: ${profit}")
        print("------------------")