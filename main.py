# ==========================================
#              STUDENT INFORMATION
# ==========================================

# Input section
name = input("Enter your name: ")
age = int(input("Enter your age: "))
year = int(input("Enter your date of birth: "))
course = input("Enter your course: ")
college = input("Enter your college name: ")
subjects = int(input("Enter the number of subjects: "))
marks = float(input("Enter your total marks: "))
fees = float(input("Enter your total fees: "))
paid_fees = float(input("Enter your paid fees: "))

# Calculation section
average_marks = marks / subjects
remaining_fees = fees - paid_fees

# Output section
print("\n============= Student Information =============")
print(f"Student name: {name}")
print(f"Student age: {age}")
print(f"Date of birth (year): {year}")
print(f"Course name: {course}")
print(f"College name: {college}")
print(f"Total subjects: {subjects}")
print(f"Total marks: {marks}")
print(f"Total fees: {fees}")
print(f"Fees paid: {paid_fees}")

print("\n============= Student Average Marks =============")
print(f"Total marks: {marks}")
print(f"Total subjects: {subjects}")
print(f"Average marks: {average_marks}")

print("\n============= Student Remaining Fees =============")
print(f"Total fees: {fees}")
print(f"Fees paid: {paid_fees}")
print(f"Remaining fees: {remaining_fees}")


# ==========================================
#          WEEKLY STUDY TIME TRACKER
# ==========================================

# Input section
total_hours = int(input("Enter your daily study hours: "))
total_days = int(input("Enter number of study days: "))

# Validation section
if total_hours < 0:
    print("Invalid study hours!")
elif total_days < 1 or total_days > 7:
    print("Invalid number of study days!")
else:
    # Calculation section
    weekly_study_hours = total_hours * total_days

    # Output section
    print("\n=============== Student Weekly Study Time ===============")
    print(f"Total hours per day: {total_hours}")
    print(f"Total study days: {total_days}")
    print(f"Weekly study hours: {weekly_study_hours}")

# ==========================================
#           STUDY GOAL TRACKER
# ==========================================

# Input section
study_time = int(input("Enter your daily study hours: "))
number_of_days = int(input("Enter the number of study days: "))
target_hours = int(input("Enter your targeted weekly hours: "))

# Validation section
if study_time <= 0:
    print("Invalid study time. Enter a value greater than 0.")
elif number_of_days < 1 or number_of_days > 7:
    print("Invalid number of study days. Enter between 1 and 7.")
elif target_hours <= 0:
    print("Invalid target hours. Enter a value greater than 0.")

else:
    # Calculation section
    actual_hours = study_time * number_of_days
    # Output section
    print("\n========== Weekly Study Summary ==========")
    print(f"Daily study hours: {study_time}")
    print(f"Number of study days: {number_of_days}")
    print(f"Total weekly study hours: {actual_hours}")
    print(f"Target weekly study hours: {target_hours}")

    # Goal comparison section
    if actual_hours == target_hours:
        print("Congratulations! Study goal achieved.")

    elif actual_hours > target_hours:
        print("Great! You exceeded your study goal.")

    else:
        remaining_hours = target_hours - actual_hours
        print(f"Remaining hours: {remaining_hours}")