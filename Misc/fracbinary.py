x = 0.625

p = 0
while ((2 ** p) * x) % 1 != 0 :
	print(p)
	print("Reminder =" + str((2 ** p) * x - int((2 ** p) * x)))
	p = p + 1
	print(p)

print((2 ** p) * x)

num = int((2 ** p) * x)
resn = ""

while num > 0 :
	resn = str(num%2) + resn
	num = num // 2

print(resn)

for i in range(p - len(resn)) :
	resn = "0" + resn


resn = "." + resn

print("result =", resn)
