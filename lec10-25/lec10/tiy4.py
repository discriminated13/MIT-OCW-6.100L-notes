def sort_words (sen) :
	"""
	sen is a sentence
	return a list containing all words in sen but sorted in alpha order
	"""
	l = sen.split(" ")
	l.sort()

	return l

print(sort_words("look at this photograph"))
