
# class method
class student:

    college="sistec"
    def __init__(self,name):
        self.name=name
    @classmethod
    def change_college(cls,new_college):
        cls.college=new_college  
s1=student("umesh")
s2=student("rahul")
print("before changes")
print(s1.name,s1.college)
print(s2.name,s2.college)     

student.change_college("sagar group:")
print("\nAfter Change:")
print(s1.name, s1.college)
print(s2.name, s2.college)