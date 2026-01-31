debt = 20000
salary = int(input("Enter your monthly salary: "))
savings = int(input("Enter your monthly savings goal: "))
debt_payment = int(input("Enter amount paid this month: "))

tithe = salary * 0.10
remaining = salary - savings - tithe - debt_payment

print(f"\nRemaining Cash: N{remaining}")

# --- THE LOGIC ENGINE ---
if remaining < 0:
    print("⚠️ WARNING: System Overload! You are spending more than you earn.")
    print("Action: Reduce your 'Grooming' or 'Misc' budget immediately.")
elif remaining < 5000:
    print("🟡 CAUTION: Low Resources. You are in a 'Tight State'.")
else:
    print("🟢 SAFE STATE: Your budget is healthy. Keep building.")
