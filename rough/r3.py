d = {"hello" : 3, "word" : 2, "world" : 1, "debanjan" : 13}

t = 0

for i in d :
	t = t + d[i]

print(t)

for i in d :
	d[i] = d[i] / t

print(d)
