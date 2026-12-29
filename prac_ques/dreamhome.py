ySal = float(input("Enter your yearly salary in digits: "))
ySave = float(input("Enter percentage of your salary you save dividing it by 100: "))
dHomeCost = float(input("Enter the price of your dream home: "))

downPayment = 0.25 * dHomeCost

bankInterest = 0.05
interestPM = bankInterest / 12
semiAnnualRaisePercentage = float(input("Enter your semi annual raise ad decimal: "))

amountSaved = 0
timeReq = 0

mymonthlySaving = 0

ySals = ySal

while (downPayment - amountSaved) != 0 and amountSaved <= downPayment :
	if (timeReq % 6 == 0) :
		if timeReq == 0 :
			ySal = ySal
		else :
			ySal = (ySal + (ySal * (semiAnnualRaisePercentage)))
		print("my monthly salary:", ySal/12, "time", timeReq)

	mymonthlySaving = (ySal / 12) * ySave
	amountSavedinitial = (mymonthlySaving + amountSaved)
	amountSaved = (amountSavedinitial + amountSavedinitial * interestPM)
	timeReq = timeReq + 1

	print("time:",timeReq," |monthly Salary:",ySal/12," |monthly Saving:",mymonthlySaving," |amount Saved:",amountSaved)

print(f"You will need to save your non incremented anual salary of ${ySals} with {ySave * 100}% saving for {timeReq} months")
