import random
import string

length=int(input("Enter the length of the password:")) # Taking user input for password length
print()
letters=string.ascii_letters
digits=string.digits
symbols=string.punctuation

Allcombine=letters+digits+symbols #combines all the characters in one string

password=''.join(random.choice(Allcombine) for i in range(length))
print()
print("Your generated password is :\n", password) #random generated password

