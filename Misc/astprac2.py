def stast (s, l) :
	"""
	s is a string
	l is a list
	returns a string with letters which are in s and in l and if only in
	s then a *
	"""

	sa = ""
	sflag = True

	if s == "" :
		sa = ""
	else :
		for i in range(len(s)) :
			for j in range(len(l)) :
				if s[i] == l[j] :
					sflag = True
					if sflag :
						sa = sa + s[i]
					break
				else :
					sflag = False

			if not sflag :
				sa = sa + "*"
	return sa


print(stast("apple", ["e", "i", "k", "p", "r", "s"]))
