import string
import random
import argparse

password = ""

parser = argparse.ArgumentParser()
parser.add_argument("-l", type=int)
parser.add_argument("-s", action="store_true")
parser.add_argument("-n", action="store_true")

args = parser.parse_args()
#print(args.l, args.s, args.n)

caracteres = string.ascii_lowercase + string.ascii_uppercase

if args.n == True:
    caracteres = caracteres + string.digits
if args.s == True:
    caracteres = caracteres + string.punctuation
    
for i in range (args.l):
    chose = random.choice(caracteres)
    password = password + str(chose)
print(password)


        


