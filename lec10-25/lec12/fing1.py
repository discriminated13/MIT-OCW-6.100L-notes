def count_sqrt (nums_list) :
	"""
	nums_list is a list
	assumes that list only contains list of +ve nos and no dups
	returns how many are exact sqs of elements in the same list
	"""
	n = []

	lcopy = nums_list[:]

	for i in nums_list :
		for j in lcopy :
			if i ** 2 == j :
				n.append(i)
				break

	return n


print(count_sqrt([3,4,2,1,9,25,5, 36]))
