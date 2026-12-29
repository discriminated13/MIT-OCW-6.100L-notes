import random

def sorted(l) :
	"""
	l is a list
	checks if l is sorted
	"""
	for i in range(len(l) - 1) :
#		print([l[i], l[i+1]])
		if l[i] > l[i + 1] :
			return False

	return True

def bogo(l) :
	"""
	l is a list
	returns sorted list
	"""
	guesses = 0
	while not sorted(l) :
		guesses = guesses + 1
#		print([l, guesses])
		random.shuffle(l)
	return [l, guesses]

l = [8, 4, 3, 0, 1, 2, 13]
a = [1, 2, 3, 5, 6, 8, 9]
print(bogo(a))
