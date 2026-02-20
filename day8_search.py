# Day 8 Upgrade - Search + Totals (with Done line)

def load_jobs(filename="jobs.txt"):
    jobs = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue

            data = line.split("|")
            name = data[0]
            address = data[1]
            material = data[2]
            profit = float(data[3])

            jobs.append({
                "name": name,
                "address": address,
                "material": material,
                "profit": profit
            })
    return jobs


def print_job(job):
    print(f"\nCustomer: {job['name']}")
    print(f"Address: {job['address']}")
    print(f"Material: {job['material']}")
    print(f"Profit: ${job['profit']:,.2f}")
    print("------------------")


jobs = load_jobs()

print("\n--- Roofing Job Search ---")
search = input("Search customer name (or press Enter to show all): ").strip().lower()

total_profit = 0
matches = 0

for job in jobs:
    total_profit += job["profit"]
    if search == "" or search in job["name"].lower():
        print_job(job)
        matches += 1

print(f"\nTotal Jobs: {len(jobs)}")
print(f"Matches Shown: {matches}")
print(f"Total Profit: ${total_profit:,.2f}")
print(f"Average Profit: ${total_profit/len(jobs):,.2f}")
print("\n✅ Done.") 