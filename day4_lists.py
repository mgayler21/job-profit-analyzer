# Day 4 - Lists + Summary Stats

print("=== Job Profit Tracker ===")

name = input("Enter your name: ")

profits = []  # this will store profit numbers for each job

num_jobs = int(input("How many jobs do you want to enter profits for? "))

for i in range(num_jobs):
    profit = float(input(f"Enter profit for job #{i + 1}: "))
    profits.append(profit)

total = sum(profits)
average = total / len(profits)
best_job = max(profits)
worst_job = min(profits)
yearly_estimate = total * 12  # simple estimate based on current batch of jobs

print("\n--- Profit Summary ---")
print(f"Owner: {name}")
print(f"Jobs entered: {len(profits)}")
print(f"Total profit: ${    total:.2f}")
print(f"Average profit per job: ${  average:.2f}")
print(f"Best job profit: ${ best_job:.2f}")
print(f"Worst job profit: ${worst_job:.2f}")
print("----------------------")
print(f"Estimated yearly profit (based on this batch): ${yearly_estimate}")
