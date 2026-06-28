import random
numbers = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '()']
alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l',
             'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
print("welcome to password generator.")
nr_numbers = int(input("how many number of letters password do you want.\n"))
nr_symbols = int(input("how many numbers would you like\n"))
nr_alphabets = int(input("how many alphabets would you like to have.\n "))
password_list = []
for char in range(0, nr_numbers):
    password_list.append(random.choice(numbers))
for char in range(0, nr_symbols):
    password_list.append(random.choice(symbols))
for char in range(0, nr_alphabets):
    password_list.append(random.choice(alphabets))
print(password_list)
random.shuffle(password_list)
print(password_list)
passc = ""
for char in password_list:
    passc += char
print(f"Your generated passcode is :", passc)
