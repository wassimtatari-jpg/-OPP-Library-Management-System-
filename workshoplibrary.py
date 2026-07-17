class Person:
    def __init__(self,first_name,last_name,age):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age
   
    def show_info(self):
        print(f"your full name is {self.first_name} {self.last_name}  ")
        print(f"Your Age is : {self.age}")
    def person_email(self,email):
        self.email=email
    def person_natinality(self,nationality):
        self.nationality=nationality
class Student(Person):
    def __init__(self, first_name, last_name, age,student_id,):
        super().__init__(first_name, last_name, age)
        self.student_id=student_id
        self.borrowed_books=[]
        self.member=False
    def show_info(self):
        super().show_info()
        print(f"student id : {self.student_id}")
        print(f"Your Nationality is {self.nationality}")
        print(f"Your Email is : {self.email}")
        print("-"*50)
    def subscription(self):
        if self.member:
            print("you are welcome ")
        else:
            print("you are not a member in our library")
    def borrow(self,book):
        if book.available:
            self.borrowed_books.append(book)
            book.available=False
            print("borrowed book is succsufuul")
        else:
            print("book not available")
    def return_book(self,book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available=True
            print("return book is done")
        else:
            print("This book not borrowed to this student")
class Librarian(Person):
    def __init__(self, first_name, last_name, age,employee_id):
        super().__init__(first_name, last_name, age)
        self.employee_id=employee_id
    def show_info(self):
        super().show_info()
        print(f"Your ID is {self.employee_id}")
        print(f"Your Salary is {self.amount}") 
        print(f"Employment Start Date is {self.start_date} ")
        print(f"-"*50)
    def emp_start_date(self,start_date):
        self.start_date=start_date
    def salary(self,amount):
        self.amount=amount
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.available=True
    def show_info(self):
        print(f"Book name : {self.title}-- Book author: {self.author}.")
        print("*"*50)
    def borrow(self):
        self.available=False
        print("This book is borrowed")
    def return_book(self):
        self.available=True
        print("book is available right now")
student1=Student("Wassim","Tatari",38,8001)
student1.person_email("wassimtatari@gmail.com")
student1.person_natinality("syrian")
student2=Student("Mohamed","Masoudi",33,8002)
student2.person_email("masoudi33@gmail.com")
student2.person_natinality("Marocain")
student3=Student("Salem","Aslan",30,8003)
student3.person_email("salem@gmail.com")
student3.person_natinality("canadian")
list_students=[student1,student2,student3]
employ1=Librarian("adam","zibiti",24,9000)
employ1.emp_start_date("1-1-2025")
employ1.salary(5000)
employ2=Librarian("ousama","chaal",29,9001)
employ2.emp_start_date("14-7-2026")
employ2.salary(2500)
employes=[employ1,employ2]
book1=Book("Sahara","Amjad Namani")
book2=Book("Summer in tangier","Bader Najoumi")
book_list=[book1,book2]
while True:
    print("**Welcome to our app Menu**")
    print("-"*25)
    print("1-Display all students")
    print("2-Display all employes")
    print("3-Display all books")
    print("4-Borrow book")
    print("5-Return book")
    print("6-Add student")
    print("7-Add book")
    print("8-Add employ")
    print("9-Exist")
    choice=(input("Enter your choice : "))
    if choice=="1":
        print("Studnet list:")
        for student in list_students:
            student.show_info()
    elif choice=="2":
        print("Librarian list :")
        for employ in employes:
            employ.show_info()
    elif choice=="3":
        print("Book list : ")
        for book in book_list:
            book.show_info()
    elif choice=="4":
        print("follow all steps to borrow a book")
        student_id=int(input("Enter your id : "))
        found_student=None
        for student in list_students:
            if student.student_id==student_id:
                found_student=student
                break
        if found_student:
            print("student found")
        else:
            print("student not found")
        book_name=input("Enter book name :")
        found_book=None
        for book in book_list:
            if book.title.lower().strip()==book_name.lower().strip():
                found_book=book
                break
        if found_book:
            print("book found")
        else:
            print("book not found")
        if found_student and found_book:
            found_student.borrow(found_book)
    elif choice=="5":
        print("follow all steps to return book")
        student_id=int(input("Enter your ID :"))
        found_student=None
        for student in list_students:
            if student.student_id==student_id:
                found_student=student
                break
        if found_student:
            print("Student found")
        else:
            print("student not found")
        return_book_name=input("Enter book name :")
        found_book=None
        for book in book_list:
            if book.title.lower().strip()==return_book_name.lower().strip():
                found_book=book
                break
        if found_book:
            print("book found")
        else:
            print("book not found")
        if found_student and found_book:
            found_student.return_book(found_book)
    elif choice=="6":
        print("Follow all steps to add new student!!")
        first_name=input("Enter first name :")
        last_name=input("enter last name : ")
        age=int(input("Enter age :"))
        student_id=int(input("Enter student id : "))
        email=input("Enter email : ")
        nationality=input("Enter nationality : ")
        new_student=Student(first_name,last_name,age,student_id)
        new_student.person_email(email)
        new_student.person_natinality(nationality)
        list_students.append(new_student)
        print("New student added ")
    elif choice=="7":
        print("Follow all steps to add new book!!")
        titlte=input("Enter book title :")
        author=input("Enter book author : ")
        new_book=Book(titlte,author)
        book_list.append(new_book)
        print("new book added")
    elif choice=="8":
        print("Follow all steps to add new employ!!")
        first_name=input("Enter first name : ")
        last_name=input("Enter last name : ")
        age=int(input("Enter age : "))
        employ_id=int(input("Enter Id :"))
        start_work=input("Enter your start date of work  example(1-1-1988)")
        salary=int(input("Enter salary : "))
        new_employ=Librarian(first_name,last_name,age,employ_id)
        new_employ.emp_start_date(start_work)
        new_employ.salary(salary)
        employes.append(new_employ)
        print("New employ is added ")
    elif choice=="9":
        print("see you again")
        break
    else:
        print("invalid operation please choisse a number existe")
       
    
    

    



    
     
 
          

       
    


    
  
    


