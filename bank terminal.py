accounts = {
          "alex": {
               "password": 111, "balance": 403
          },
          "nata": {
               "password": 222, "balance": 890
          },
          "kiri": {
               "password": 3, "balance": 153
          }
}
def login():
     while True:
          account_name_in = input("write your name: ")
          if account_name_in in accounts:
               while True:
                    password = input("write your password: ")
                    if password == accounts[account_name_in]["password"]:
                         break
                    else:
                         print("your password is incorrect, please try again")
               break
          else:
               print("this user doesn't exist, please try again")

     return account_name_in
account_name = login()

def withdraw():
     while True:
          withdraw_amount = int(input("wright amount you want to withdraw: "))
          print(withdraw_amount)
          withdraw_question = input("is this amount you want to withdraw? yes or no: ")
          if withdraw_question == "yes":
               accounts[account_name]["balance"] -= withdraw_amount
               print("the action completed")
               break
          else:
               print("please write the amount again")
withdraw()

while True:
     action = input("what would you like to do? "
                    "\nknow your balance, "
                    "\nwithdraw or deposit: ")
     if action == "balance":
          print("your balance is:", accounts[account_name]["balance"], "$")
          break
     elif action == "withdraw":
          while True:
               withdraw_amount = int(input("wright amount you want to withdraw: "))
               print(withdraw_amount)
               withdraw_question = input("is this amount you want to withdraw? yes or no: ")
               if withdraw_question == "yes":
                    accounts[account_name]["balance"] -= withdraw_amount
                    print("the action completed")
                    break
               else:
                    print("please write the amount again")
     elif action == "deposit":
          while True:
               deposit_amount = int(input("print amount you want deposit: "))
               print(deposit_amount)
               deposit_question = input("is this amount you want to deposit? yes or no: ")
               if deposit_question == "yes":
                    accounts[account_name]["balance"] += deposit_amount
                    print("the action completed")
                    break
               else:
                    print("please write the amount again")
     elif action == "stop":
          break





