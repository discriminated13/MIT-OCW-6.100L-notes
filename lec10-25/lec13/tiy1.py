def pairwise_div (num, deno) :
	"""
	num and deno are the same sized list of numbers
	returns a new list whose elems are pair wise div of elem in num / deno

	raise a Value error if deno contains a 0
	"""
	res = []

	for i in range(len(num)) :
		if deno[i] != 0 :
			number = (num[i] / deno[i])
			res.append(number)
		else :
			raise ValueError("the divisor is 0 and is",i+1,"th element of the second matrix")
	return res


l1 = [4, 5, 6, 12, 1000, 20, 10]
l2 = [1, 2, 3, 24, 100, 10, 5]

print(pairwise_div(l1, l2))

