secretNum = 4
guess = int(input("Your guess: "))
gflag = False

if guess in range(secretNum - 10, secretNum + 11) :
	gflag = True


if gflag :
	print("You are in the range of the Secret number")
else :
	print("You are far away")

