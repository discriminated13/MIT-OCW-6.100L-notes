def remove_and_sort (Lin, k) :
	"""
	Lin is a list of ints
	k is an int  >= 0
	mutates Lin to remove the first k elements in Lin and then sort the Lin
	"""
	Lcopy = Lin[:]
	print(Lcopy)
	for i in range(len(Lcopy)) :
		if i < k :
			del(Lin[0])

	Lcopy.clear()
	Lin.sort()


l = [1, 6, 3, 4, 8, 13, 5, 20, 17]
k = 2

remove_and_sort(l, k)

print(l)
