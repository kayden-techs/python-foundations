# This is a comment (the computer ignores this)
name = "Introvert Programmer KAYDEN"
is_faithful = True

if is_faithful == True:
    print(name + " is on the Path to Greatness.")
else:
    print("Keep searching for wisdom.")
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# 1. THE HOME PAGE
@app.route('/')
def home():
    # This displays your HD company profile
    return "Welcome to KD Technologies: Nigeria's System Experts"

# 2. ABOUT PAGE
@app.route('/about')
def about():
    return "KD Technologies is a growing tech company focusing on Systems and Apps."

# 3. USER LOGIN LOGIC
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        # Logic: If username exists, go to Dashboard
        return redirect('/dashboard')
    return "User Login Page"

# 4. ADMIN LOGIN (High Security)
@app.route('/admin')
def admin_login():
    return "Admin-Only Management Portal"

if __name__ == "__main__":
    app.run(debug=True)
