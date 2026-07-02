students={}
def add_student():
    roll=input("Enter Roll Number: ")
    name=input("Enter Name: ")
    marks=int(input("Enter Marks: "))
    students[roll]={
        "name":name,
        "marks": marks
        }
    print("Student Added Successfully")
def view_student():
    roll=input("Enter Roll Number: ")
    if roll in students:
        print("Name: ",students[roll]["name"])
        print("Marks: ",students[roll]["marks"])
    else:
        print("Student Not Found")

def update_marks():
    roll=input("Enter Roll Number: ")
    if roll in students:
        marks=int(input("Enter Marks: "))
        students[roll]["marks"]=marks
        print("Marks Updated Successfully")
    else:
        print("Student Not Found")

def delete_student():
    roll=input("Enter Roll Number: ")
    if roll in students:
        del students[roll]
        print("Student Deleted Successfully")
    else:
        print("Student Not Found")

def show_student():
    if len(students)==0:
        print("No Records")

    for roll,info in students.items():
        print("Roll: ",roll)
        print("Name: ",info["name"])
        print("Marks: ",info["marks"])

while True:
    print("====Student Record====")
    print("1.Add Student")
    print("2.View Student")
    print("3.Update Student")
    print("4.Delete Student")
    print("5.Show Student")
    print("6.Exit")
    choice=int(input("Enter Your Choice: "))
    if choice==6:
        print("Exit")
        break
    if choice==1:
        add_student()
    elif choice==2:
        view_student()
    elif choice==3:
        update_marks()
    elif choice==4:
        delete_student()
    elif choice==5:
          show_student()
    else:
        print("Invalid Choice!")
        
    

