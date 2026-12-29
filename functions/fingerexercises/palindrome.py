def is_palindrome (s) :
	"""
	s: a string
	output: True if s is a palindrome
	"""
	num = len(s)
	yes = 0
	no = 0

	for i in range(num) :
		if (s[i] == s[(num - 1) - i]) :
			yes = yes + 1
		else :
			no = no + 1

	print("yes:",yes,"no:",no,"num:",num)
	return yes == num 
	

print(is_palindrome("222"))
print(is_palindrome("2222"))
print(is_palindrome("abcddca"))
