name = input("What is your name? ")
jobs = int(input("How many roof jobs this month? "))
profit = float(input("What is the profit per job? "))

monthly_profit = jobs * profit

print("\n----- Summary -----")
print("Name:", name)
print("Jobs:", jobs)
print("Profit per job: $", profit)
print(f"Estimated Monthly Profit: ${monthly_profit:.2f}")

if monthly_profit >= 20000:
    print("Great month! You're scaling up 🚀")
elif monthly_profit >= 10000:
    print("Solid progress. Keep pushing 💪")
else:
    print("Room to grow. Next month is yours 📈") 