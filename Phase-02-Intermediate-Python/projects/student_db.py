import csv
import os

DB_FILE = "students.csv"

def init_db():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["ID", "Name", "Age", "Grade"])

def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    grade = input("Enter Grade: ")
    
    with open(DB_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([student_id, name, age, grade])
    print("✅ Student added!")

def view_students():
    print("\n--- 🎓 Student Records ---")
    with open(DB_FILE, "r") as f:
        reader = csv.reader(f)
        next(reader) # Skip header
        for row in reader:
            print(f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Grade: {row[3]}")

def main():
    init_db()
    while True:
        print("\n--- 📝 Student Database ---")
        print("1. View Students")
        print("2. Add Student")
        print("3. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            view_students()
        elif choice == '2':
            add_student()
        elif choice == '3':
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
