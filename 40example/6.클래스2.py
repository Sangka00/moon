class Student:
    def __init__(self, name,age, like):
        self.name = name
        self.age = age
        self.like=like
    def StudentInfo(self):
        print("이름:", self.name)
        print("나이:", self.age)
        print("좋아하는 것:", self.like)    
        
a = Student("홍길동", 20, "축구")
a.StudentInfo()
b = Student("김철수", 25, "농구")
b.StudentInfo() 
    