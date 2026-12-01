class BankAccount:
    def __init__(self,username,password,balance =0):
        self.username = username
        self.password = password
        self.balance  = balance
    def Deposit(self,amount):
        if amount>0:
            self.balance += amount
            print("deposit is sucessfull")
            print("current balance is",self.balance)
        else:
            print("Deposit amount must be greater than zero")
    def Widrawal(self,amount):
        if amount<=0:
            print("widrawal amount must be greater than zero")
        elif amount>self.balance:
            print("insuffient balance")
        else:
            self.balance = self.balance - amount
            print("widrawal is successfull")
            print("Remaining Balance is :",self.balance)
       
    def CheckBalance(self):
            print("current balance is :",self.balance)

account = BankAccount("Asha","1234",10000)
attempts = 3

for i in range(attempts):
    print("Login your Account...")
    username = input("User ID:")
    password = input("Password:")
    if username == account.username and password == account.password:
        print("Login Successfull")
        account.CheckBalance()
        while True:
          print("Menu")
          print("1.Deposit")
          print("2.Widraw")
          print("3.Checkbalance")
          print("4.Exit")
          choice = int(input("enter the choice"))
          if choice == 1:
              amount =int(input("enter the amount :"))
              account.Deposit(amount)
          elif choice == 2:
              amount =int(input("enter the widrawal amount :"))
              account.Widrawal(amount)
          elif choice == 3:
              account.CheckBalance()
          elif choice == 4:
             print("Thank You!")
             break    
          else:
            print("invalid choice")
        break
    else:
        print("invlaid username and password")
        if i == attempts - 1:
            print("Blocked,Try after 48 hours")
        else:
            print("accounts remaining :",attempts-i-1)
