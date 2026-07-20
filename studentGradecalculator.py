
# 2nd mini project
# Studet Grade Calculator

print("=====student GRade calculator=====")

name=input("enter your name: ")
roll=input("enter your roll number: ")

maths=float(input("enter maths marks: "))
physics=float(input("enter physics marks: "))
chemistry=float(input("enter chemistry marks: "))
english=float(input("enter english marks: "))
python=float(input("enter python marks: "))

total=maths+physics+chemistry+english+python
percentage=(total/500)*100


if percentage >=90:
    grade = "O"
elif percentage >=80:
    grade = "A+"
elif percentage >=70:
    grade = "A"
elif percentage >=60:
    grade = "B+"
elif percentage >=50:
    grade = "B"
elif percentage >=40:
    grade = "C+"
elif percentage >=35:
    grade = "c"
else:
    print("Fail")


print("\n-----STUDENT REPORT-----\n")
print("Name:", name)
print("Roll No:", roll)
print("Total marks", total)
print("Percentage:", percentage)
print("Grade:", grade)
print("----------------------------")
