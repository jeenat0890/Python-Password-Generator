import random
import string

print("===== Password Generator =====")

while True:
    length = int(input("Enter password length: "))

    if length <= 0:
        print("Please enter a positive number")
    elif length <= 3:
        print("Please enter a number greater than 3 for a secure password")
    else:
        break

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password)