def reverse (l):
	"""
	l is a list
	returns reversed list
	"""
	if len(l) == 1 :
		if type(l[0]) != list :
			return l
		else :
			return [reverse(l[0])]
	else :
		if type(l[0]) != list :
			return reverse(l[1:]) + [l[0]]
		else :
			m = [reverse(l[0])]
			return reverse(l[1:]) + m

l = [[1,2],3,4,[[5,6], [7,8]]]
print(reverse(l))
