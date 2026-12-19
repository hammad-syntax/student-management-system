
def Student(records):
    with open("Student Management System.txt", "w") as file:
        for roll_no, data in records.items():
            file.write(f"Roll No: {roll_no} | Name: {data["name"]} | Age: {data["age"]} | Course: {data["course"]}\n")

def add_student(records):
    while True:
        name = input("Enter Student Name: ")
        if name.replace(" ", "").isalpha():
            break
        print("Invalid Name! Letters Only")

    while True:
        try:    
            roll_no = int(input("Enter Student Roll No: "))
            break
        except ValueError:
            print("Invalid Roll No! Numbers only")
    if roll_no in records:
           print("Roll No Already Exists!")
           return

    while True:        
            Course = input("Enter Course Name: ")
            if Course.replace(" ", "").isalpha():
                break
            print("Invalid Course! Letters only")

    while True:
         try:
            age = int(input("Enter Age: "))
            break
         except ValueError:
              print("Enter Valid Age! Numbers Only")

    records[roll_no] = {'name': name, 'roll_no': roll_no, 'age': age, 'course': Course}
    Student(records)
    print("Student Added Successfully!")

def view_student(records):
     if not records:
          print("No Record Found!\n")
          return
     print("\n----- Student Records -----")
     for roll_no, data in records.items():
          print(f"Roll No: {roll_no} | Name: {data['name']} | Age: {data['age']} | Course: {data['course']}")
     print("----------------------------")

def update_student(records):
     try:
          roll_no = int(input("Enter Student Roll No: "))
     except ValueError:
          print("Enter Valid Roll No!")
          return

     if roll_no not in records:
          print("Student Not Found!\n")
          return

     new_name = input("Enter New Name: ")
     new_course = input("Enter New Course: ")
     try:
          new_age = int(input("Enter New Age: "))
     except ValueError:
          print("Enter Valid Age! Numbers Only\n")
          return

     records[roll_no] = {'name': new_name, 'age': new_age, 'course': new_course}
     Student(records)
     print("Student Updated!\n")

def delete_student(records):
     try:
          roll_no = int(input("Enter Student Roll No: "))
     except ValueError:
          print("Enter Valid Roll No! \n")
          return
     if roll_no in records:
          del records[roll_no]
          Student(records)
          print("student Deleted Successfully!\n")
     else:
          print("Student Not Found!\n")

def main():
     records = {}
     print("=== Student Management System ===\n")
     while True:
          print("1. Add Student")
          print("2. View All Students")
          print("3. Update Student")
          print("4. Delete Student")
          print("5. Exit")
          ch = input("Choose an Option: ")

          if ch == '1':
               add_student(records)
          elif ch == '2':
               view_student(records)
          elif ch == '3':
               update_student(records)
          elif ch == '4':
               delete_student(records)
          elif ch == '5':
               print("GoodBye!")                   
               break
          else:
               print("Invalid Option!\n")

if __name__ == '__main__':
     main()
