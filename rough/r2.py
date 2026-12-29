d1 = {"hello" : 1, "dj" : 2, "i" : 5}
d2 = {"hello" : 20, "debanjan" : 3, "i" : 10, "tea" : 100}

d3 = {}

d = 0
s = 0

for i in d1 :
	if i in d2 :
		d3[i] = d1[i] + d2[i]
		d = d + abs(d1[i] - d2[i])
	else :
		d3[i] = d1[i]
		d = d + d1[i]

for i in d2 :
	if i in d2 and i not in d1:
		d3[i] = d2[i]
		d = d + d2[i]
print(d3)

for i in d3 :
	s = s + d3[i]

print(s)
print(d)
