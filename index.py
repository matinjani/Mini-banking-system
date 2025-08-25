
acc_no={

        "name": str("Mateen"),
        "pin": int(3004),
        "balance": float(4000)
    }

def view_balance(label="Balance"):
  print(f"{label}=  {acc_no['balance']}")
#view_balance()

def deposit_money():
  money=int(input("Enter the amount you want to deposit.  "))
  acc_no["balance"]+=money
  print(f"{money}Rs. deposited in your account.")
#deposit_money()
#view_balance()
def withdraw():
  withdraw=int(input("Enter the amount you want to withdraw."))
  if withdraw <=acc_no["balance"]:
   acc_no['balance']-=withdraw
   print("You have withdraw your money")
  else:
    print("Sorry! low balance")

#withdraw()
#view_balance()
def main_menu():
 while True:
  print("\n\t-----Main Menu-----")
  print("1.View balance")
  print("2.Deposit")
  print("3.Withdraw")
  print("4.Exit")
  choice=input("Enter the number.  ")
  if choice=="1":
    view_balance()
  elif choice=="2":
    deposit_money()
    view_balance("New balance ")
  elif choice=="3":
    view_balance("Available balance ")
    withdraw()
    view_balance("Remaining balance")
  elif choice=="4":
   print ("Thanks! for using ATM.")
   break
  else:
    print("Invalid choice! Choose from given options. ")


while True:
   print("\t🏦 Welcome to Python ATM")
   password=int(input("Enter the pin for your atm.  "))
   if acc_no["pin"]== password:
    print("\t----✅ Login successful----")
    print("Mateen! welcome to this ATM. ")
    main_menu()
   else:
    print("\t---❌ Invalid pin!---")
    print("Try with original Pin.")
   break
