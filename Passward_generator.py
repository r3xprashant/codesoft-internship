import random
smchars="abcdefghijklmnopqrstuvwxyz"
cpchars="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
num="1234567890"
spcharater="!@#$%&*"
smlength=int(input("Enter number of the small character :"))
cplength=int(input("Enter  number of the capital character :"))
numlength=int(input("Enter number of the numbers :"))
splength=int(input("Enter number of the special character :"))
password=""
for a in range(smlength):
    password+=random.choice(smchars)
for a in range(cplength):
    password+=random.choice(cpchars)
for a in range(numlength):
    password+=random.choice(num)
for a in range(splength):
    password+=random.choice(spcharater)
print(password)