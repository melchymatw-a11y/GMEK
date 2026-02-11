Name = input("What is your name?")
print(Name)
age = int(input("What is your age?"))
print(age)
marks = float(input("Enter your marks"))
print(marks)
bonus = marks*(10/100)
print(bonus)
total = marks + bonus
print(total)
if total >= 80 and total <= 100:
    print("A")
elif total >= 70 and total <= 79:
    print("B")
elif total >= 60 and total <= 69:
    print("C")
elif total >= 50 and total <= 59:
    print("D")
elif total <= 50:
    print("Fail")
else:
    print("Please enter a number between 1 and 100")



