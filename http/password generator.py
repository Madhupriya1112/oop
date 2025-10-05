#password generator
import random
lower = "abcdefghijklmnopqrstuvwxyz"
upper = "ABCDEFGHIJKLMNOPRSTUVWXYZ"
numbers = "0123456789"
symbols = "@$%&/"
all = lower+upper+numbers+symbols
length = 13
password =" ".join(random.sample(all,length))
print(password)
