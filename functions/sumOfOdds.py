def sum_odd (a, b) :
	"""
	INput: two ints
	Output: sum of all the ints btn a and b which are odd
	"""
	sum = 0

	for i in range(a, b + 1) :
		if i % 2 != 0 :
			sum = sum + i

	return sum


print(sum_odd(2,7))
