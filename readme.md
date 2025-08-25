📝 Overview

The Python ATM Simulator is a simple command-line project that mimics the basic functionalities of an ATM machine. Users can log in using a PIN, check their balance, deposit money, and withdraw cash. The program maintains account details such as name, PIN, and balance in a dictionary, making it an easy project to understand and extend.

📦 Features

Secure Login: Requires correct PIN authentication before access.

View Balance: Displays current account balance.

Deposit Money: Allows users to add money to their account.

Withdraw Money: Withdraws amount if sufficient balance is available.

Menu-Driven System: Simple text-based menu for navigation.

Error Handling: Prevents overdraft withdrawals and invalid menu choices.

🚀 How It Works

The program starts by asking for a PIN code.

If the entered PIN matches, the user is logged in.

The Main Menu offers four options:

1 → View Balance

2 → Deposit Money

3 → Withdraw Money

4 → Exit ATM

Deposits increase balance, withdrawals reduce balance, and the updated balance is displayed after each transaction.

💡 Example Workflow
🏦 Welcome to Python ATM
Enter the pin for your atm.  3004
----✅ Login successful----
Mateen! welcome to this ATM. 

-----Main Menu-----
1.View balance
2.Deposit
3.Withdraw
4.Exit
Enter the number.  1
Balance=  4000.0

Enter the number.  2
Enter the amount you want to deposit.  1000
1000Rs. deposited in your account.
New balance =  5000.0

Enter the number.  3
Available balance =  5000.0
Enter the amount you want to withdraw. 2000
You have withdraw your money
Remaining balance=  3000.0

⚙️ Requirements

Python 3.x

Runs in terminal / command prompt (no external libraries required).

🎯 Use Case

This project is great for:

Beginners practicing Python dictionaries, loops, and conditionals.

Students building mini-projects for learning.

Anyone who wants to understand basic banking logic simulation.