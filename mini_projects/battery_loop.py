target = 45000  # Cost of the battery
current_savings = 0
month = 0
monthly_deposit = int(input("How much can you drop monthly? "))

# This loop runs as long as savings are less than the target
while current_savings < target:
    month = month + 1
    current_savings = current_savings + monthly_deposit
    print(f"Month {month}: Progress = N{current_savings}")

print(f"\nTarget Reached! It took {month} months to hit N{target}.")
