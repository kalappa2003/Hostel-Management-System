import csv
import os

FILE_NAME = "students.csv"

# Create file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Age", "Room_No", "Phone"])


class HostelManagement:

    def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        room_no = input("Enter Room Number: ")
        phone = input("Enter Phone Number: ")

        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([student_id, name, age, room_no, phone])

        print("✅ Student added successfully!\n")


    def view_students(self):
        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(row)
        print()


    def search_student(self):
        search_id = input("Enter Student ID to search: ")
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if row[0] == search_id:
                    print("Student Found:", row)
                    found = True
                    break

        if not found:
            print("❌ Student not found\n")


    def delete_student(self):
        delete_id = input("Enter Student ID to delete: ")
        rows = []
        found = False

        with open(FILE_NAME, "r") as file:
            reader = csv.reader(file)
            rows = list(reader)

        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            for row in rows:
                if row[0] != delete_id:
                    writer.writerow(row)
                else:
                    found = True

        if found:
            print("🗑 Student deleted successfully!\n")
        else:
            print("❌ Student not found\n")


def main():
    system = HostelManagement()

    while True:
        print("===== Hostel Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            system.add_student()
        elif choice == "2":
            system.view_students()
        elif choice == "3":
            system.search_student()
        elif choice == "4":
            system.delete_student()
        elif choice == "5":
            print("Exiting program...")
            break
        else:
            print("Invalid choice\n")


if __name__ == "__main__":
    main()
