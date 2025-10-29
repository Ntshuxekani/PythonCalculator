# grade_calculator.py

# Step 1: Get user input
# Ask the user for their name and marks for three subjects
name = input("Enter your name: ")

# Convert the input from text to numbers using int()
mark1 = int(input("Enter your mark for subject 1: "))
mark2 = int(input("Enter your mark for subject 2: "))
mark3 = int(input("Enter your mark for subject 3: "))

# Step 2: Calculate the average
average = (mark1 + mark2 + mark3) / 3

# Step 3: Determine the grade using if–elif–else statements
if average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

# Step 4: Check if the student passed or failed (pass mark = 50)
if average >= 50:
    result = "Passed"
else:
    result = "Failed"

# Step 5: Display the results
print("\n--- Student Report ---")
print("Name:", name)
print("Average Mark:", round(average, 2))  # rounded to 2 decimal places
print("Grade:", grade)
print("Result:", result)

# Step 6 (Bonus): Add an encouraging message
if result == "Passed":
    if grade == "A":
        print("🌟 Excellent work,", name + "! Keep it up!")
    elif grade == "B":
        print("👏 Great job,", name + "! You’re doing really well.")
    elif grade == "C":
        print("👍 Good effort,", name + "! You can aim even higher next time.")
    else:  # grade D
        print("🙂 You passed,", name + "! Keep studying to improve even more.")
else:
    print("💪 Don’t give up,", name + "! Study hard and you’ll do better next time.")
