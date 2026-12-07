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


# in bash
#!/bin/bash

# 1. Create a dummy 'database' file if it doesn't exist
# Format: username:password
DB_FILE="users.txt"

if [ ! -f "$DB_FILE" ]; then
    echo "kimmy:pass123" > "$DB_FILE"
    echo "admin:admin789" >> "$DB_FILE"
    echo "[System] Created initial database."
fi

echo "--- Git Bash Login System ---"

# 2. Get User Input
read -p "Enter Username: " input_user
# The '-s' flag in 'read' hides the password characters as you type (for security)
read -s -p "Enter Password: " input_pass
echo "" # Just to move to a new line after password input

# 3. Search the database
# We use 'grep' to look for a line that matches "username:password" exactly
if grep -q "^$input_user:$input_pass$" "$DB_FILE"; then
    echo "✅ Login Successful! Welcome, $input_user."
    # Here you could trigger another script or command
else
    echo "❌ Invalid credentials. Access Denied."
    exit 1
fi
