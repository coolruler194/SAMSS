import json


def save_students(students):

    try:
        with open("students.json", "w") as file:
            json.dump(students, file)

        print("Records saved successfully.")

    except:
        print("Error saving records.")


def load_students():

    try:
        with open("students.json", "r") as file:
            students = json.load(file)

        return students

    except:
        return []