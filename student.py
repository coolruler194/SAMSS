from academics import calculate_average, determine_grade, determine_risk, calculate_fee_balance
from validation import validate_name, validate_units, validate_score, validate_attendance, validate_fees


def register_student(students):

    name = input("Enter student name: ")

    if not validate_name(name):
        print("Invalid name.")
        return

    student_id = input("Enter student ID: ")

    try:
        units = int(input("Enter number of units: "))

        if not validate_units(units):
            print("Units must be greater than 0.")
            return

    except:
        print("Invalid input for units.")
        return

    scores = []

    for i in range(units):

        while True:
            try:
                score = float(input(f"Enter score for unit {i+1}: "))

                if validate_score(score):
                    scores.append(score)
                    break
                else:
                    print("Score must be between 0 and 100.")

            except:
                print("Invalid input.")

    avg = calculate_average(scores)
    grade = determine_grade(avg)
    risk = determine_risk(avg)

    # Attendance input
    try:
        attendance = float(input("Enter attendance percentage: "))

        if not validate_attendance(attendance):
            print("Attendance must be between 0 and 100.")
            return

    except:
        print("Invalid attendance value.")
        return

    # Fee records
    try:
        total_fees = float(input("Enter total fees required: "))
        amount_paid = float(input("Enter amount paid: "))

        if not validate_fees(total_fees) or not validate_fees(amount_paid):
            print("Invalid fee values.")
            return

    except:
        print("Invalid fee input.")
        return

    fee_balance = calculate_fee_balance(total_fees, amount_paid)

    student = {
        "id": student_id,
        "name": name,
        "units": units,
        "scores": scores,
        "average": avg,
        "grade": grade,
        "risk": risk,
        "attendance": attendance,
        "total_fees": total_fees,
        "amount_paid": amount_paid,
        "fee_balance": fee_balance
    }

    students.append(student)

    print("Student registered successfully.")


def view_students(students):

    if not students:
        print("No student records available.")
        return

    for s in students:

        print("\n-----------------------")
        print("Student ID:", s["id"])
        print("Name:", s["name"])
        print("Units:", s["units"])
        print("Scores:", s["scores"])
        print("Average:", round(s["average"], 2))
        print("Grade:", s["grade"])
        print("Risk Level:", s["risk"])
        print("Attendance:", s["attendance"], "%")
        print("Total Fees:", s["total_fees"])
        print("Amount Paid:", s["amount_paid"])
        print("Fee Balance:", s["fee_balance"])