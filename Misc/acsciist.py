import string

s = string.ascii_lowercase
l = ['z' , 'p', 'x', 'b', 'b']
a = "debanjan"
print(len(a))
flag = True

for i in range(len(s)) :
	for j in range(len(l)) :
		if s[i] != l[j] :
			flag = True
		else :
			flag = False
			break
	if flag :
		a = a + s[i]

print(len(a))
print(s)
print(l)
