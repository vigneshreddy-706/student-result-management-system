import json
import os

class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks.values()) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 60:
            return "C"
        else:
            return "D"


class GradeBook:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        self.load()

    def add_student(self):
        roll = input("Enter Roll Number: ")
        name = input("Enter Name: ")

        marks = {}
        n = int(input("How many subjects? "))

        for i in range(n):
            subject = input("Enter subject name: ")
            score = int(input(f"Enter marks for {subject}: "))
            marks[subject] = score

        self.students.append(Student(roll, name, marks))
        print("✅ Student added successfully")

    def view_students(self):
        if not self.students:
            print("❌ No students found")
            return

        for s in self.students:
            print(f"{s.roll_no} | {s.name} | Avg: {s.average():.2f} | Grade: {s.grade()}")

    def save(self):
        with open(self.filename, "w") as f:
            json.dump(
                [
                    {
                        "roll_no": s.roll_no,
                        "name": s.name,
                        "marks": s.marks
                    }
                    for s in self.students
                ],
                f,
                indent=4
            )

    def load(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                data = json.load(f)
                for s in data:
                    self.students.append(
                        Student(s["roll_no"], s["name"], s["marks"])
                    )


def main():
    gb = GradeBook()

    while True:
        print("\n===== Student Result Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            gb.add_student()
        elif choice == "2":
            gb.view_students()
        elif choice == "3":
            gb.save()
            print("💾 Data saved. Exiting...")
            break
        else:
            print("❌ Invalid choice, try again")


main()
