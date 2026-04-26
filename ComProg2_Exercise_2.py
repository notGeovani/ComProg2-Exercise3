try:
    note = input("Enter a short note: ")

    with open("notes.txt", "w") as file:
        file.write(note)

    print("Note saved successfully!")

except Exception as e:
    print("Error:", e)



try:
    with open("notes.txt", "r") as file:
        content = file.read()
        print("\nFile Content:")
        print(content)

except FileNotFoundError:
    print("File not found!")


try:
    new_note = input("\nEnter another note: ")

    with open("notes.txt", "a") as file:
        file.write("\n" + new_note)

    print("\nUpdated Content:")
    with open("notes.txt", "r") as file:
        print(file.read())

except Exception as e:
    print("Error:", e)

