# Shared Variable
balance = 100

def deposit(amount):
    global balance
    print(f"Attempting to deposit: N{amount}")
    # Simulate a delay where the OS might switch tasks
    temp = balance
    temp = temp + amount
    balance = temp 

def withdraw(amount):
    global balance
    print(f"Attempting to withdraw: N{amount}")
    # Simulate a delay
    temp = balance
    temp = temp - amount
    balance = temp

# --- UNSAFE EXECUTION ---
# Imagine these happen so fast the 'balance' hasn't updated yet
print(f"Starting Balance: N{balance}")

# In a truly unsafe system, both functions read '100' at the same time
# before either one finishes saving the new total.
deposit(50)   # Expected 150
withdraw(120) # Expected 30 (150 - 120)

print(f"Final Balance: N{balance}")
