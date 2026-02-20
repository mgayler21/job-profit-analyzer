SquareCount = input("Number of squares? ")
PriceperSq = input("Price per square? ")
LaborCost = input("Labor cost? ")

TotalEstimate = (float(SquareCount) * float(PriceperSq)) + float(LaborCost)

print("\n----- Summary -----")
print("Square Feet:", SquareCount)
print("Price per Square: $", PriceperSq)
print("Labor Cost: $", LaborCost)
print(f"Total Estimate: ${TotalEstimate:.2f}")

