# Day 6 - Saving Job Records to a File

print("=== Roofing Job Database (Saved) ===")

filename = "jobs.txt"

jobs = []

num_jobs = int(input("How many jobs do you want to log? "))

for i in range(num_jobs):
    print(f"\nEnter info for Job #{i + 1}")

    customer = input("Customer name: ")
    address = input("Job address: ")
    material = input("Roof material: ")
    profit = float(input("Profit: "))

    job = {
        "customer": customer,
        "address": address,
        "material": material,
        "profit": profit
    }

    jobs.append(job)


# Save to file
with open(filename, "a") as file:
    for job in jobs:
        line = f"{job['customer']}|{job['address']}|{job['material']}|{job['profit']}\n"
        file.write(line)


# Summary
total = 0

print("\n--- Job Report ---")

for job in jobs:
    total += job["profit"]

    print("\nCustomer:", job["customer"])
    print("Address:", job["address"])
    print("Material:", job["material"])
    print(f"Profit: ${job['profit']:,.2f}")

average = total / len(jobs)

print("\n------------------")
print(f"Saved to file: {filename}")
print(f"Total Jobs: {len(jobs)}")
print(f"Total Profit: ${total:,.2f}")
print(f"Average Profit: ${average:,.2f}")
print("------------------")