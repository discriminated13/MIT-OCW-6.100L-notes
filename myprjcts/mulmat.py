def mul_matrices (m1, m2, n) :
	"""
	m1 and m2 are the matrices of  nxn order
	returns a new matrix of the values from m1 x m2
	"""
	result = [[], [], []]

	for i in range(len(m1)) :
		for j in range(len(m2)) :
			num = 0
			for k in range(n) :
				num = num + m1[i][k] * m2[k][j]
#				print(num)
			result[i].append(num)

	return result


l1 = [[1, 2, 3],
	[4, 5, 6],
	[7, 8, 9]]

l2 = [[10, 11, 12],
	[13, 14, 15],
	[16, 17, 18]]

n = len(l1)

#print(n)
print(mul_matrices(l1, l2, n))
