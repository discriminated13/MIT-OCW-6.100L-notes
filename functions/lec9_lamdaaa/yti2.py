def char_counts (s) :
	"""
	s is a string object of lowercase 
	return a tuple where the 1st ele is the number of vowels in s a
	and sec ele is no of consonants
	"""
	vow = 0
	cons = 0

	for i in range(len(s)) :
		if s[i] in "aeiou" :
			vow = vow + 1
		else :
			cons = cons + 1

	return (vow, cons)


print(char_counts("debanjan"))
