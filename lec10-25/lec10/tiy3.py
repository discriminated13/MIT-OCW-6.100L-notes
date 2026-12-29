def count_words (sen) :
	"""
	sen is a string of sentence
	returns how many words are in sen
	"""
	l = sen.split(" ")
	n = len(l)

	return n


print(count_words("Hello it's me"))
