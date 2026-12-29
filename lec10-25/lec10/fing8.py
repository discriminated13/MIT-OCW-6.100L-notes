def same_chars (s1, s2) :
	"""
	s1 and s2 are strings
	returns boolean if a char in s1 is also in s2 otherwise false
	"""
	yes = 0
	no = 0

	for i in s1 :
		if i in s2 :
			yes = yes + 1
		else :
			no = no + 1
	for i in s2 :
		if i in s1 :
			yes = yes + 1
		else :
			no = no + 1
	print(yes)
	print(no)
	return yes > no




print(same_chars("abc", "cab"))
print(same_chars("abccc", "caaab"))
print(same_chars("abcd", "cabaa"))
print(same_chars("abcabc", "cabz"))
