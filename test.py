#welcome to the test
import random
name = input("what is you name? \n")
greet = random.randint(1,10)
if greet <=5:
    print("low five")
elif greet>=5:
    print("hi five")

print(name)