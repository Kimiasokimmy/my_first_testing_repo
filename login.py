# Simulated User Database: {username: password}
users_db = {
    "kimmy": "pass123",
    "admin": "admin_secure_789",
    "student": "study_hard"
}

def login():
    print("--- System Login ---")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    # Check if username exists AND password matches
    if username in users_db and users_db[username] == password:
        print(f"\n✅ Login Successful! Welcome, {username}.")
        return True
    else:
        print("\n❌ Invalid username or password. Please try again.")
        return False

# Running the function
if __name__ == "__main__":
    success = login()
    if success:
        print("Redirecting to Dashboard...")
