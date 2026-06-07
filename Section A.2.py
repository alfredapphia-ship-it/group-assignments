score = int(input("enter your grade: "))
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif  score >= 60:
    grade = "D"
else:
    grade = "F"
if grade in ["A", "B", "C"]:
    print("Grade:", grade)
    print("PASS")
    
else:
    print("FAIL")
