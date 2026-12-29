initialAmount = float(input("Enter initial deposit"))
costofHouse = 800000
downPay = 0.25 * costofHouse

error = 100.0

numGuesses = 0

ratio = downPay / initialAmount

rl = 0
rh = 1

guess = (rh + rl) / 2

while abs(downPay - (initialAmount * ((1 + (guess / 12)) ** 36))) >= error :

	if (downPay > (initialAmount * ((1 + (guess / 12)) ** 36))) :
		rl = guess
	else :
		rh = guess
	
	guess = (rl + rh) / 2
	numGuesses = numGuesses + 1

	print("guess =",guess," |number of Guesses:",numGuesses," |error=",error," |subst=",(downPay - (initialAmount * ((1 + (guess / 12)) ** 36))))

print(f"Number of Guesses: {numGuesses}")
print("rate of interest =", guess)

