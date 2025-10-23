import time

def create_account(users):
    while True:
        username = input("Set username: ").strip()
        if not(username):
            print("You must set username: ")
            continue
        if username in users:
            print("This username is already taken. ")
            continue

        password = input("Enter password: ")
        password2 = input("Confirm password: ")
        if password != password2:
            print("Passwords don't match. Please try again.")
            continue
        users[username] = password
        print("Account created successfully.")
        break
def login(users):
    attempts = 3
    while attempts > 0:
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if users.get(username) == password:
            print("Login successful.")
            return True
        if users.get(username) != password:
            attempts -= 1
        if attempts == 0:
            print("3 failed attempts. Please wait 10 seconds...")
            time.sleep(10)
            return False
        else:
            print(f"Login failed. Remaining attempts: {attempts}")


def main():
    users = {}

    while True:
        print("\n=== Menu ===")
        print("1. Create account")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice (1-3): ")

        if choice == "1":
            create_account(users)
        elif choice == "2":
            login(users)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again. ")

if __name__ == "__main__":
    main()
