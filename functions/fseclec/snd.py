def criteria (m) :
	"""
	m is an int
	outputs wheather m is even or not
	"""
	return m % 2 == 0

def apply (criteria, n) :
	"""
	Criteria is a function that takes a number and returns a bool
	n is an integer
	output returns how many ints 0 to n match the criteria
	"""

	yes = 0
	no = 0

	for i in range (n + 1) :
		if criteria (i) == True :
			yes = yes + 1
		else :
			no = no + 1
	return yes


print(apply(criteria, 10))

