cube = 59319
epsilon = 0.01

low = 1
high = cube

guess = (low + high) / 2
num_guesses = 0

while abs(cube - guess ** 3) >= epsilon :
	if guess ** 3 > cube :
		high = guess
	else :
		low = guess

	guess = (high + low) / 2
	num_guesses = num_guesses + 1

	print("number of Guesses:",num_guesses,"|Low:",low,"|High:",high,"|Guess:",guess)
