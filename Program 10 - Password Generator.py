import random

Letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

Numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

Symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the pyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))

nr_symbols = int(input(f"How many symbols would you like?\n"))

nr_numbers = int(input(f"How many numbers would you like?\n"))

#Hard LVL - randomised

password_list = []

for char in range(1, nr_letters + 1):
  password_list.append(random.choice(Letters))
  
for char in range(1, nr_symbols + 1):
  password_list.append(random.choice(Symbols))

for char in range(1, nr_numbers + 1):
  password_list.append(random.choice(Numbers))

random.shuffle(password_list)

password = ""
for char in password_list:
  password += char

print(f"your password is: {password}")