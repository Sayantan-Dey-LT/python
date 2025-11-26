weight = float(input("Enter your weight(in kg):"))
height = float(input("Enter you height(in meters):"))

BMI = weight/(height*height)

if BMI>=27.5:
    print("High Risk")
elif BMI<27.5 and BMI>=23:
    print("Moderate Risk")
elif BMI<23 and BMI>=18.5:
    print("Low Risk")
else:
    print("Risk of nutritional  deficiency disease")
