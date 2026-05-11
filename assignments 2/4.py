# Exam Eligibility System

# Student information
attendance = 70       # attendance percentage
fees_paid = False     # True if fees are paid, False if not

# Check if student can write the exam
if attendance > 75 and fees_paid:
    print("You are allowed to write the exam")  # Both conditions are met

else:
    # Explain why the student is not allowed

    if attendance <= 75:
        print("You cannot write the exam: Attendance is too low")

    if not fees_paid:
        print("You cannot write the exam: Fees are not paid")