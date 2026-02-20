def greet_user(name):
    print(f"Welcome back, {name} 👋")


def calculate_monthly_profit(jobs, profit_per_job):
    total = jobs * profit_per_job
    return total
def estimate_yearly_profit(monthly):    
    return monthly * 12
    profit = calculate_monthly_profit(jobs, profit_per_job)

def show_summary(name, jobs, profit_per_job):
    greet_user(name)


    profit = calculate_monthly_profit(jobs, profit_per_job)
    yearly = estimate_yearly_profit(profit)

    print("\n--- Monthly Summary ---")
    print(f"Jobs completed: {jobs}")
    print(f"Average profit per job: ${profit_per_job}")
    print(f"Total monthly profit: ${profit}")
    print("------------------------")
    print(f"Estimated yearly profit: ${yearly}")

# Main Program
print("=== Roofing Business Dashboard ===")

user_name = input("Enter your name: ")
jobs_done = int(input("How many jobs this month? "))
avg_profit = float(input("Average profit per job: "))

show_summary(user_name, jobs_done, avg_profit)
    