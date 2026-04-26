def main():
    try:
        username = input("Enter username: ").strip()
        
        if username == "":
            raise ValueError("Username cannot be empty.")

        age_input = input("Enter age: ").strip()
        age = int(age_input)

        if age <= 0:
            raise ValueError("Age must be a positive number.")

        # Save to file
        with open("users.txt", "a") as file:
            file.write(f"{username} - {age}\n")

        print("\nUser saved successfully!\n")

    except ValueError as ve:
        print(f"Input Error: {ve}")

    except Exception as e:
        print(f"Unexpected Error: {e}")

    finally:
        # Display all users
        try:
            print("\nSaved Users:")
            with open("users.txt", "r") as file:
                print(file.read())
        except FileNotFoundError:
            print("No users found yet.")

        print("\nSystem complete.")


if __name__ == "__main__":
    main()