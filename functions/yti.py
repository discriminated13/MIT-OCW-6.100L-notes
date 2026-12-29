#Start of function (div_by) -------------------
def div_by (n, d) :
	"""
	n and d are ints > 0
	Returns True if d divides n evenly otherwise it is false
	"""
	return (n % d == 0)
#End of function (div_by) ----------------------

print(div_by(10, 3))
print(div_by(195, 13))
	
