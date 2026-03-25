# x=int(input("Enter a number: "))
# for i in range(1,11):
#     print(x,"x",i,"=",x*i)

# x=int(input("Enter a number: "))
# i=1
# while i<=10:
#     print(x,"x",i,"=",x*i)
#     i+=1
# for i in range(1,11):
#     for j in range(1,11):
#         print(i,"x",j,"=",i*j)
#     print()

# i=1
# while i<=5:
#  print(i*"*"," ")  
#  i+=1
# i=4
# while i>=1:
#  print(i*"*")  
#  i-=1
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j," ",end="")
#     print()
# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j," ",end="")
#     print()
# 5
# 4 5
# 3 4 5
# 2 3 4 5
# 1 2 3 4 5

# for i in range(5,0,-1):
#     for j in range(i,6):
#         print(j," ",end="")
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(i," ",end="")
#     print()
# num=1
# for i in range(1,6): 
#         for j in range(1,i+1): 
#             print(num,end=" ") 
#             num+=1  
#         print()
# total=0
# a="yes"
# while a=="yes":
#     x=input("Enter a item name: ")
#     y=int(input("quantity of items: "))
#     z=int(input("price of one item: "))
#     total+=y*z
#     print("Total price of all items is",total)      
#     a=(input("add another item:(yes/no) "))
# calculator
# a="yes"
# while a=="yes":
#     z=int(input("select one of the operations:+(1),-(2),*(3),/(4),5 for exit: "))
#     if z==5:
#         print("Exiting...")
#         break

#     x=float(input("Enter first number: "))
#     y=float(input("Enter second number: "))

#     if z==1:
#         print("Total is",x+y)
#     elif z==2:
#         print("Total is",x-y)
#     elif z==3:
#         print("Total is",x*y)
#     elif z==4 and x!=0 and y!=0:
#         print("Total is",x/y)
#     else:
#         print("Cannot divide by zero.")

#     a=(input("add another number:(yes/no) "))      
#ATM 
try:
    with open("pin.txt","r") as f:
        PIN=int(f.read())
except:
    PIN=1234
try:    
    with open("balance.txt","r") as f:
        balance=int(f.read())
except:
    balance=10000
attempts=0
transactions=[]
try:
    with open("transactions.txt","r") as f:
        for line in f:            
             transactions.append(line.strip())
except:
     pass
while attempts<3:
    entered_pin=int(input("Enter your PIN: "))

    if entered_pin==PIN:
        print("Access granted.Please selcet your choice from the menu.")

        while True:
            choice=int(input("1. Check balance\n2. Withdraw money\n3. Deposit money\n4. mini-statement\n5.PIN change\n6.Exit\n")) 
            if choice==1:
                print("Your balance is",balance)
            elif choice==2:
                amount=int(input("Enter the amount to withdraw: "))
                if amount<=balance:
                    balance-=amount
                    entry = f"Withdrawn: {amount}"

                    transactions.append(entry)

                    with open("transactions.txt", "a") as f:
                        f.write(entry + "\n")
                        with open("balance.txt","w") as f:
                            f.write(str(balance))
                    print("Withdrawal successful. Your new balance is",balance  )
                else:
                    print("Insufficient funds.")
            elif choice==3:
                amount=int(input("Enter the amount to deposit: "))
                balance+=amount
                entry = f"Diposited: {amount}"

                transactions.append(entry)

                with open("transactions.txt", "a") as f:
                    f.write(entry + "\n")
                    with open("balance.txt","w") as f:
                            f.write(str(balance))
                print("Deposit successful. Your new balance is",balance)
            elif choice==4:
                    print("\n Mini-Statement:")
                    if len(transactions)==0:
                        print("No transactions yet.")
                    else:
                        for t in transactions:
                            print(t) 
            elif choice==5:
                confirm_PIN=int(input("Enter your current PIN to confirm: "))
                if confirm_PIN==PIN:
                    new_pin1=int(input("Enter your new PIN: ")) 
                    new_pin2=int(input("Confirm your new PIN: "))
                    if new_pin2==new_pin1:
                        PIN=new_pin1
                        with open("pin.txt","w") as f:
                            f.write(str(PIN))
                        print("PIN change is sucessful")
                    else:
                        print("PINs do not match. PIN change failed.")
            elif choice==6: 
                print("thank you for using our ATM. Goodbye!")
                break 
            else:
                print("Invalid choice. Please select a valid option from the menu.")
        break
    else:
        attempts+=1
        print("Incorrect PIN. attempts left:",3-attempts)
else:    
    print("Too many incorrect attempts. Access denied.")           
