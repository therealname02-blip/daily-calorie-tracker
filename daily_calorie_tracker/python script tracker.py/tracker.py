# tracker.py
# Author: Lakshay gupta
# Date: 03/10/25 to 07/10/25
# submition date: 07/10/25
# Project Title: Daily Calorie Tracker CLI , By :- Jyoti ma'am
# Description: A simple command-line tool to log meals, track calories, compare against daily limit,
# and optionally save a session log to a file.

# Task 1: Setup & Introduction
print("Welcome to the Daily Calorie Tracker!")
print("This tool helps you log your meals, calculate total and average calories,")
print("compare against your daily limit, and get a summary report.")
print("Let's get started!\n")

# Task 2: Input & Data Collection
# Ask how many meals to enter
num_meals = int(input("How many meals do you want to log today? "))

meal_names = []  # List to store meal names
calories = []    # List to store calorie amounts

for i in range(num_meals):
    meal_name = input(f"Enter the name of meal {i+1}: ").strip()
    meal_cal = float(input(f"Enter the calories for {meal_name}: "))  # Use float for more precision
    meal_names.append(meal_name)
    calories.append(meal_cal)

# Task 3: Calorie Calculations
total_calories = sum(calories)
average_calories = total_calories / len(calories) if calories else 0

daily_limit = float(input("Enter your daily calorie limit: "))

# Task 4: Exceed Limit Warning System
if total_calories > daily_limit:
    status = "EXCEEDED! Watch your intake tomorrow."
else:
    status = "Within limits! Great job."

# Task 5: Neatly Formatted Output
print("\n" + "="*40)
print("DAILY CALORIE SUMMARY")
print("="*40)
print("Meal Name\tCalories")
print("-" * 40)
for name, cal in zip(meal_names, calories):
    print(f"{name}\t\t{cal}")

print("-" * 40)
print(f"Total Calories:\t{total_calories:.2f}")
print(f"Average per Meal:\t{average_calories:.2f}")
print(f"Daily Limit:\t{daily_limit}")
print(f"Status:\t\t{status}")
print("="*40)

# Task 6 (Bonus): Save Session Log to File
save_log = input("\nDo you want to save this session log to a file? (y/n): ").strip().lower()
if save_log == 'y':
    from datetime import datetime  # Import for timestamp
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    filename = "calorie_log.txt"
    
    with open(filename, "w") as file:
        file.write(f"Calorie Tracker Session Log\n")
        file.write(f"Timestamp: {timestamp}\n")
        file.write(f"Daily Limit: {daily_limit}\n\n")
        file.write("Meal Details:\n")
        file.write("Meal Name\tCalories\n")
        file.write("-" * 40 + "\n")
        for name, cal in zip(meal_names, calories):
            file.write(f"{name}\t\t{cal}\n")
        file.write("-" * 40 + "\n")
        file.write(f"Total Calories: {total_calories:.2f}\n")
        file.write(f"Average per Meal: {average_calories:.2f}\n")
        file.write(f"Status: {status}\n")
    
    print(f"Session log saved to {filename}")

print("\nThanks for using the Daily Calorie Tracker! Have a healthy day.")
