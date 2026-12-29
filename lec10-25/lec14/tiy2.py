def find_in_L (Ld, k) :
	"""
	Ld is a list of dicts
	k is an int
	Returns true if k is a key in any dict of Ld otw false
	"""
	yes = 0

	for elem in Ld :
		if k in elem :
			yes = yes + 1

	return yes > 0

d1 = {1 : 2, 3 : 4, 5 : 6}
d2 = {2 : 4, 4 : 6}
d3 = {1 : 1, 3 : 9, 4 : 16, 5 : 25}

print(find_in_L([d1, d2, d3], 2))
print(find_in_L([d1, d2, d3], 25))
