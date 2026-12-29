def root_of (x) :
	"""
	INput: X is an int whose sq root we need to find
	Output: the sq root of x and the number of iterations needed
	"""

	epsilon = 0.001

	low = 1
	high = x

	guess = (low + high) / 2
	num_guesses = 0

	while abs(guess ** 2 - x) >= epsilon :

		if guess ** 2 >= x :
			high = guess
		else :
			low = guess

		guess = (low + high) / 2
		num_guesses = num_guesses + 1

	print("Number of Guesses:",num_guesses)
	return guess


print(root_of(400))
