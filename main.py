students=[]

def add_student():
    name=input("enter Student name:")
    roll_no=input("Enter roll number:")
    course=input("Enter course:")
    student={
        "name":name,
        "roll_no":roll_no,
        "course":course
    }
    students.append(student)
    print("Student add successfully!")
def view_students():
    if not students:
        print("No students found:")
    else:
        for student in students:
            print(student)
while True:
    print("\n--- Student Management System---")
    print("1.Add Student")
    print("2.View Students")
    print("3.Exit")

    choice= input("Enter your choice:")
    if choice =="1":
        add_student()
    elif choice =="2":
        view_students()
    elif choice =="3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")