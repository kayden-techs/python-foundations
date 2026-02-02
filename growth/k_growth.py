name = "KAYDEN"
goal = "Tech Founder"
print(f"I am a {name} and I will be a {goal}.")

# A simple loop to show persistence
attempts = 0
success = False

while not success:
    attempts += 1
    print(f"Attempt {attempts}: Refining my approach...")
    if attempts == 3: # Let's say the 3rd time is the charm
        success = True
        print("Success! Connection established.")
def check_interest(signal, action):
    if signal == "waistline_move" and action == "get_number":
        return "Target Acquired. Proceed to bungalow build."
    else:
        return "Continue coding. Increase value."
# Run the test
print(check_interest("waistline_move", "get_number"))
def ask_number():
    response = input("Did she mention a boyfriend? (yes/no): ")
    try:
        if response.lower() == "yes":
            raise ValueError("Compliance Test Detected")
        else:
            print("Success. Save contact to 'Future Bungalow Queen'.")
    except ValueError as e:
        print(f"Status: {e}. Action: Stay calm, maintain eye contact, re-issue command.")

ask_number()
