az=input("I will check if you type a letter or any other thing: ")
if az.isalpha():
    print("You have typed a letter of the alphabet")
elif az.isdigit():
    print("You have typed a Digit")
else:
    print("You have typed something else(like a special character or symbol)")