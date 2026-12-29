x = int(input("Input the number to find cube root of?"))
y = int(input("What you think the ans is?"))

print("Current estimated cube is: ", y**3)

g = (y - ((y**3-x)/(3*y**2)))
print(g)

