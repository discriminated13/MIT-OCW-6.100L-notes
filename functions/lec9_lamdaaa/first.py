def apply (criteria, n) :
	"""
	inputs a fn and an int and returns the count of evens
	"""

	yes = 0
	for i in range (n + 1) :
		if criteria(i) :
			yes = yes + 1

	return yes


print(apply(lambda x : x % 2 == 0, 100))
yes = (lambda x : x % 5 == 0) (10)
no = (lambda x : x % 5 == 0) (1)
print(yes)
print(no)
