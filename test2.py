username = "Sodiq1063"
password = "Opeyemi@12"

user1 = input("Enter username: ")
user2 = input("Enter password: ")

while user1 != username:
    print("Incorrect username")
    user1 = input("Enter username: ")

while user2 != password:
    print("Incorrect password")
    user2 = input("Enter password: ")

print("Correct username")
print("Correct password")
print("Login successful")