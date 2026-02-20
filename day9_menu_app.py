# Day 9 - Menu App (Mini Roofing CRM)

FILENAME = "jobs.txt"

def load_jobs():
    jobs = []
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                if len(parts) != 4:
                    continue
                name, address, material, profit = parts
                jobs.append({
                    "name": name,
                    "address": address,
                    "material": material,
                    "profit": float(profit)
                })
    except FileNotFoundError:
        # If file doesn't exist yet, start empty
        pass
    return jobs

def save_job(job):
    with open(FILENAME, "a") as file:
        file.write(f"{job['name']}|{job['address']}|{job['material']}|{job['profit']}\n")

def print_job(job):
    print(f"\nCustomer: {job['name']}")
    print(f"Address: {job['address']}")
    print(f"Material: {job['material']}")
    print(f"Profit: ${job['profit']:,.2f}")
    print("------------------")

def add_job():
    name = input("Customer name: ").strip()
    address = input("Address: ").strip()
    material = input("Roof material: ").strip()

    while True:
        profit_str = input("Profit: ").strip()
        try:
            profit = float(profit_str)
            break
        except ValueError:
            print("Please enter a number (example: 8400 or 8400.50).")

    job = {"name": name, "address": address, "material": material, "profit": profit}
    save_job(job)
    print("✅ Job saved.")

def view_all(jobs):
    if not jobs:
        print("No jobs saved yet.")
        return
    print("\n--- All Jobs ---")
    for job in jobs:
        print_job(job)

def search_jobs(jobs):
    term = input("Search customer name: ").strip().lower()
    found = 0
    for job in jobs:
        if term in job["name"].lower():
            print_job(job)
            found += 1
    print(f"\nMatches: {found}")

def totals(jobs):
    if not jobs:
        print("No jobs to total yet.")
        return
    total_profit = sum(j["profit"] for j in jobs)
    print(f"\nTotal Jobs: {len(jobs)}")
    print(f"Total Profit: ${total_profit:,.2f}")
    print(f"Average Profit: ${total_profit/len(jobs):,.2f}")

def rewrite_file(jobs):
    with open(FILENAME, "w") as file:
        for j in jobs:
            file.write(f"{j['name']}|{j['address']}|{j['material']}|{j['profit']}\n")


def delete_job(jobs):
    if not jobs:
        print("No jobs to delete.")
        return

    print("\n--- Delete a Job ---")
    for idx, job in enumerate(jobs, start=1):
        print(f"{idx}) {job['name']} - {job['address']} - ${job['profit']:,.2f}")

    while True:
        choice = input("Enter job number to delete (or press Enter to cancel): ").strip()

        if choice == "":
            print("Cancelled.")
            return

        if choice.isdigit():
            num = int(choice)

            if 1 <= num <= len(jobs):
                removed = jobs.pop(num - 1)
                rewrite_file(jobs)
                print(f"✅ Deleted: {removed['name']} ({removed['address']})")
                return

        print("Please enter a valid job number.")

def edit_job(jobs):
    if not jobs:
        print("No jobs to edit.")
        return

    print("\n--- Edit a Job ---")
    for idx, job in enumerate(jobs, start=1):
        print(f"{idx}) {job['name']} - {job['address']} - {job['material']} - ${job['profit']:,.2f}")

    while True:
        choice = input("Enter job number to edit (or press Enter to cancel): ").strip()
        if choice == "":
            print("Cancelled.")
            return
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(jobs):
                job = jobs[num - 1]

                print("\nLeave blank to keep current value.")
                new_address = input(f"New address [{job['address']}]: ").strip()
                new_material = input(f"New material [{job['material']}]: ").strip()
                new_profit = input(f"New profit [{job['profit']}]: ").strip()

                if new_address != "":
                    job["address"] = new_address
                if new_material != "":
                    job["material"] = new_material
                if new_profit != "":
                    try:
                        job["profit"] = float(new_profit)
                    except ValueError:
                        print("Profit must be a number. Edit cancelled.")
                        return

                rewrite_file(jobs)
                print(f"✅ Updated: {job['name']}")
                return

        print("Please enter a valid job number.")        

def main():
    while True:
        jobs = load_jobs()  # reload each loop so it's always up-to-date

        print("\n=== Roofing Job Tracker ===")
        print("1) Add Job")
        print("2) View All Jobs")
        print("3) Search Jobs")
        print("4) Totals / Average")
        print("5) Exit")
        print("6) Delete Job")
        print("7) Edit Job")

        choice = input("Choose: ").strip()

        if choice == "1":
            add_job()
        elif choice == "2":
            view_all(jobs)
        elif choice == "3":
            search_jobs(jobs)
        elif choice == "4":
            totals(jobs)
        elif choice == "5":
            print("Later 👋")
        elif choice == "6":
            delete_job(jobs)  
        elif choice == "7":
            edit_job(jobs)      
            break
        else:
            print("Pick 1-5.")

main()