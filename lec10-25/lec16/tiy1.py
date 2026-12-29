def total_len_recur (L) :
	"""
	L is a list of strings
	returns the sum of all the string length in L
	"""
	if len(L) == 0 :
		return 0
	elif len(L) == 1 :
		return len(L[0])
	else :
		return total_len_recur(L[1:]) + len(L[0])


test = ["ab", "c", "defgh", "a", "bxy"]
print(total_len_recur(test))
