#BMI Calculator
def calculate_bmi(weight_kg, height_m):
    bmi=weight_kg/(height_m**2)
    return bmi

print("BMI Calculator")
weight=float(input("What is your weight(kg)"))
height=float(input("What is your height(m)"))

bmi= calculate_bmi(weight,height)
print(f"Your bmi is {bmi}")

#Interpretation
if bmi <=18.5:
    print("Underweight")
elif bmi <=25.9:
    print("Normal")
elif bmi <=29.9:
    print("Above average")
else:
    print("Obese")