print("===== Expense Tracker =====")

# Total expense
total = 0

# Ask how many expenses
n = int(input("How many expenses do you want to enter? "))

# Get expenses
for i in range(n):
    expense = float(input(f"Enter expense {i+1}: ₹"))
    total += expense

# Display result
print("\n----- Result -----")
print("Total Spent: ₹", total)
print("Thank you for using Expense Tracker!")
# Expense Tracker

## Description
#A simple Python Expense Tracker that calculates the total amount spent by the user.

## Features
# Takes multiple expenses as input
# Calculates total spending Displays the final total

## Technologies Used
#Python

## Concepts Used
# Variables
# Input/Output
# for Loop
# Arithmetic Operations
# Accumulator Pattern