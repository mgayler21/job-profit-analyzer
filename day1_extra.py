print("Roof Job Estimator")

sqft = float(input("Square footage: "))
price_per_sqft = float(input("Price per sqft: "))

total = sqft * price_per_sqft

print(f"Estimated Price: ${total:.2f}")
