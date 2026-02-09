import random
import string

length = int(input("Enter the length of password:"))
password = ""
chars = string.ascii_letters + string.digits + string.punctuation

for i in range(length):
    password += random.choice(chars)

print(password)
