# Day 1 - Python Basics

# 1. Variables
name = "Max"
age = 35
job = "Project Manager"

print("Name:", name)
print("Age:", age)
print("Job:", job)

print("-" * 35)

# 2. User Input
user_name = input("What is your name? ")
user_city = input("What city are you in? ")

print("Hello", user_name)
print("You are in", user_city)

print("-" * 35)

# 3. Math
hours_worked = float(input("Hours worked this week: "))
hourly_rate = float(input("Hourly rate: "))

pay = hours_worked * hourly_rate

print("Weekly Pay: $", pay)

print("-" * 35)

# 4. Simple Logic
if pay >= 1000:
    print("Great week! 💰")
else:
    print("Keep pushing 💪")

print("-" * 35)

# 5. Mini Summary
print("Summary")
print("-------")
print("Name:", user_name)
print("City:", user_city)
print(f"Pay: ${pay:.2f}")
# 6. Roofing Bonus Calculator

roof_jobs = int(input("How many roof jobs this month? "))
avg_profit = float(input("Average profit per job: "))

monthly_profit = roof_jobs * avg_profit

print(f"Monthly Profit: ${monthly_profit:.2f}")

if monthly_profit >= 20000:
    print("Strong month for JACO 💪")
else:
    print("Room to grow 🚀")
print("---- Practice ----")

test_number = int(input("Enter a number: "))

if test_number > 10:
    print("Greater than 10")
else:
    print("10 or less")    