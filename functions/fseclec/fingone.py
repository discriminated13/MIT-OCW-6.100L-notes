def root_of (n) :
	"""
	inputs a number 
	outputs the sqrt of that num
	"""

	epsilon = 0.001
	low = 1
	high = n
	guess = (low + high) / 2

	while abs(guess ** 2 - n) >= epsilon :
		if guess ** 2 >= n :
			high = guess
		else :
			low = guess
		guess = (low + high) / 2

	return guess

def count_nums_within_range (n, epsilon) :
	"""
	n is an int > 2
	epsilon is a positive number < 1
	returns how many integers have a sqrt within the epsilon of n
	"""
	num = int((n + epsilon ) ** 2)
	numless = int((n - epsilon) ** 2)
	count = 0

	for i in range (numless, num + 1) :
		print(i)
		if root_of (i) >= (n - epsilon) and root_of(i) <= (n + epsilon) :
			count = count + 1

	return count


print(count_nums_within_range (10, 1))
