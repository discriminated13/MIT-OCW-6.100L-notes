def win(n, d) :
	"""
	n is an int
	returns hwo many ways the team can win
	"""
	print(d)
	if n in d :
		return d[n]
	else :
		ans = win(n-1, d) + win(n-2, d) + win(n-3, d)
		d[n] = ans
		return ans

d = {0 : 0, 1 : 1, 2 : 2, 3 : 3}
print(win(600, d))
