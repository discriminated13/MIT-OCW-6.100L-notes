x = 54321
eps = 0.01
num_guesses = 0

low = 0
high = x

guess = (low + high) / 2.0

while abs(guess ** 2 - x) >= eps :
	if ((guess ** 2) > x) :
		high = guess
	else :
		low = guess

	guess = (low + high) / 2.0
	num_guesses = num_guesses + 1

	print("number of Guesses =",num_guesses," |guess =",guess," |High =",high," |Low =",low)
