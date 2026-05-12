import random    
    
name = input("Enter customer name: ")  
account_no = float(input("Enter your account number: ")) 
balance = random.randint(100000, 999999)        
    
print("\nAccount created successfully!") 
print("Welcome,", name)    
    
while True:    
    print("----- Bank Menu -----")     
    print("1. Check Balance")     
    print("2. Deposit Money")     
    print("3. Withdraw Money")     
    print("4. Exit")    
    
    choice = input("Enter your choice (1-4): ")    
    
    if choice == "1":    
        print("Current balance:", balance)    
    
    elif choice == "2":    
        deposit = float(input("Enter amount to deposit: "))         
        balance = balance + deposit         
        print("Money deposited successfully!")         
        print("New balance:", balance)    
    
    elif choice == "3":    
        withdraw = float(input("Enter amount to withdraw: "))         
        if withdraw <= balance:               
            balance = balance - withdraw             
            print("Money withdrawn successfully!")             
            print("New balance:", balance)    
        else:    
            print("Insufficient balance!")    
    
    elif choice == "4":    
        print("Thank you for using Bank Account Manager!")    
        break

    else:           
        print("Invalid choice! Please try again.")  


with open("bank.txt", "a") as file:
    file.write("Customer Name: " + name + "\n")
    file.write("Account Number: " + str(account_no) + "\n")
    file.write("Final Balance: " + str(balance) + "\n")
