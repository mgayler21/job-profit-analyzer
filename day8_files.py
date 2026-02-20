# Day 8 - File Practice

name = input("Customer name: ")
address = input("Address: ")
material = input("Roof material: ")
profit = input("Profit: ")

# Open file in append mode (adds new data)
file = open("jobs.txt", "a")

file.write(f"{name}|{address}|{material}|{profit}\n")

file.close()

print("Job saved successfully ✅")