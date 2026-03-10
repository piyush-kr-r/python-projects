# password generator 

import string

import random

client_choice=int(input("enter password length: "))
pool=string.ascii_lowercase

answer=input("add numbers? yes/no: ")
if answer=="yes":
    pool=pool+string.digits


answer2=input("add uppercase characters yes/no: ")
if answer2=="yes":
    pool = pool+string.ascii_uppercase


answer3=input("add special characters yes/no: ")
if answer3=="yes":
    pool=pool+string.punctuation



password=""
for c in range(client_choice):
    almost=random.choice(pool)
    password+=almost

print("your password: ",password)