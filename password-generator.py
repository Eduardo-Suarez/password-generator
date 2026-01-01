#Password Generator Project
import random
#Generate the list
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

#Variable declaration
print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n")) 
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

password = ""
random_password = ""

#Eazy Level - Order not randomised:
#e.g. 4 letter, 2 symbol, 2 number = JduE&!91
#Generate normal password
for i in range(nr_letters):
    password += random.choice(letters) 
for i in range(nr_symbols):
    password += random.choice(symbols)
for i in range(nr_numbers):
    password += random.choice(numbers)

print(f"Esta es tu contraseña normal: {password}")

#Hard Level - Order of characters randomised:
#e.g. 4 letter, 2 symbol, 2 number = g^2jk8&P
#Generate random password
for i in range(nr_letters):
    random_password += random.choice(letters) 
for i in range(nr_symbols):
    random_password += random.choice(symbols)
for i in range(nr_numbers):
    random_password += random.choice(numbers)

list_password = list(random_password)
random.shuffle(list_password)
final_password = "".join(list_password)


print(f"Esta es tru contraseña final: {final_password}")