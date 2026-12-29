x = 5437890
ep = 0.01
num_guess = 0
guess = 0.0
inc = 0.0001

while abs(guess ** 2 - x) >= ep and (guess ** 2) <= x:
	guess = guess + inc
	num_guess = num_guess + 1
	if num_guess % 100000 == 0 :
		print("number of guesses:", num_guess)
		print("Current guess =",guess)
		print("guess**2 - x", (guess ** 2 - x))
	if num_guess % 1000000 == 0 :
		input("Continue")
print("num_guess =", num_guess)
print(guess, "is close to sqrt of",x)

