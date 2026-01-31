debt = 20000
salary = int(input("Enter your monthly salary: "))
savings = int(input("Enter your monthly savings goal: "))
debt_payment = int(input("Enter amount paid this month: "))

# Logic
tithe = salary * 0.10
debt_balance = debt - debt_payment
# Use the savings goal to see how many months are left for the balance
months_left = debt_balance / savings 
remaining_cash = salary - savings - tithe - debt_payment

print("--- RESULTS ---")
print(f"Remaining debt balance: N{debt_balance}")
print(f"Cash left for the month: N{remaining_cash}")
print(f"At this rate, you will clear the balance in {months_left:.1f} months.")
