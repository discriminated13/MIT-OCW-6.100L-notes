epsilon = 0.01
k = 54321
guess = k / 2
num_guesses = 0

while abs(k - guess ** 2) >= epsilon :
	guess = (guess - ((guess ** 2 - k)/(2 * guess)))
	num_guesses = num_guesses + 1
	print("number of Guesses =",num_guesses,"guess =",guess)
