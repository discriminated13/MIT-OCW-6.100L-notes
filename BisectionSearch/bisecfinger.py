n = 210

high = 1000
low = 0

guess = (high + low) / 2
num_guesses = 0

while abs(guess - n) != 0 :
	if guess > n :
		high = guess
	else :
		low = guess

	guess = (high + low) / 2
	num_guesses = num_guesses + 1 

	print("num guess =", num_guesses, " |guess =", guess, " |low =", low, " |high =", high)

