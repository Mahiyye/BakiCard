
correctpin=0000
balance=23
i=0
ridecount=0
debtamount=0
status="normal"
totalamount=0
accesgranted=False
lastoperation=["Your last operation is "]
while i<3:
    enteredpin=int(input("Enter your 4-digit pin: "))
    k=str(enteredpin)
    if  len(k)== str(correctpin):
        print("Enter 4 digit pin")
        continue
    if enteredpin==correctpin:
        print("The entry is succesful")
        accesgranted=True
    else:
        i=i+1
        print("your pin is incorrect")

    if not accesgranted:
        print("3 limit is reached")
    else:
        while True:
            print("0--Exit")
            print("1--Show balance")
            print("2--Add balance")
            print("3--Make a trip(pass the turnstile)")
            print("4--View recent transactions")
            print("5--Settings")
            selectednumber=int(input("select number "))
            if selectednumber==1:
                print("Balance: ",round(balance,2))
                lastoperation.append( "show balance")
            elif selectednumber==2:
                enteredamount=int(input("enter amount "))
                if enteredamount<0:
                    print("your must be positive")
                elif enteredamount+ balance<=100:
                    balance=enteredamount+ balance
                    balance=balance-debtamount
                else:
                    print("your daily limit has been reached")
                totalamount=totalamount+enteredamount
                lastoperation.append( " add balance")
            elif selectednumber==3:
                if status=="normal":
                    if ridecount==2 or ridecount==4:
                        balance=balance-0.36
                        ridecount=ridecount+1
                    elif ridecount==1:
                        balance=balance-0.40
                        ridecount=ridecount+1
                    elif ridecount>=5:
                        balance=balance-0.30
                        ridecount=ridecount+1
                    elif balance>0.3 and balance <0.39:
                        balance=balance-0.3
                        debtamount=debtamount+0.1
                        ridecount=ridecount+1
                    elif balance<0.3:
                        print("your card has no enough amount,you cannot enter")
                elif status=="student":
                    balance=balance-0.2
                elif status=="pensioner":
                    balance=balance-0.15
                    totalamount=totalamount+enteredamount
                lastoperation.append(" make a trip")
            elif selectednumber==4:
                N=int(input("How many last transactions to show? "))
                k=lastoperation[-N: ]
                print(k)
            elif selectednumber==5:
                    print(ridecount)
                    print(totalamount)
            elif selectednumber==0:
                    break








 


