num = int(input("Write an integer number to get its binary?:"))
result = ""

if num == 0 :
	result  = "0"
else :
	while num > 0 :
		result = str(num%2) + result
		num = num // 2
print(result)
