monthly_savings = int(input("How much can you save each month? "))
total_saved = 0

print("\n--- 6-MONTH GROWTH PROJECTION ---")

# This loop runs 6 times (for months 1 to 6)
for month in range(1, 7):
    total_saved = total_saved + monthly_savings
    print(f"Month {month}: Total Saved = N{total_saved}")

print("\nStay disciplined. This is how empires are built.")
