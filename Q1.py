class Student:

    school_name = "ABC College"

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def display_student(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("School:", Student.school_name)
        print()

    @classmethod
    def change_school_name(cls, new_name):
        cls.school_name = new_name


s1 = Student("Rohit", 20, "Python")
s2 = Student("Ishika", 21, "Java")

s1.display_student()
s2.display_student()

Student.change_school_name("XYZ College")

s1.display_student()
s2.display_student()