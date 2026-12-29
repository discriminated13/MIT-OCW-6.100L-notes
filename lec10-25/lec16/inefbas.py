def win(n) :
	"""
	n is an int of total score
	return the ways a team can basket n
	"""
	if n == 1 :
		return 1
	elif n == 2 :
		return 2
	elif n == 3 :
		return 3
	else :
		return win(n-1) + win(n-2) + win(n-3)

print(win(7))
