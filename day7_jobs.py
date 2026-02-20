# Day 7 - Roofing Job Analyzer

profits = []

jobs = int(input("How many jobs this month?"))

for i in range(jobs):
    amount = float(input(f"Enter profit for job #{i+1}: "))
    profits.append(amount)

total = sum(profits)
average = total / len(profits)
highest = max(profits) 
lowest = min(profits)

print("\n--- Monthly Report ---")
print(f"Total Jobs: {len(profits)}")
print(f"Total Profit: ${total:.2f}")
print(f"Average Job: ${average:.2f}")
print(f"Highest Job: ${highest:.2f}")
print(f"Lowest Job: ${lowest:.2f}")
if average >= 8000:
    print("Status: Excellent month for roofing!")
elif average >= 6000:
    print("Status: Good month for roofing.")
else:
    print("Status: Needs improvement.")    
print("All Jobs:", profits)
print("Best job made:", highest)