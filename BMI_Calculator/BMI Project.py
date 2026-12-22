username=input("Enter your Name: ")
weight_kgs =float(input("Enter your Weight in Kg: "))
height_m =float(input("Enter your Height in metre: "))

if weight_kgs>0 and height_m>0:
    BMI=weight_kgs/(height_m**2)
    print(BMI)

    if BMI<18.5:
        print(username+", You are underweight")
        print("Try to increase your weight")
    elif BMI<25:
        print(username+", You are normal")
    elif BMI<30:
        print(username+", You are Overweight")
        print("try to reduce your weight")
    else:
        print(username+", You are Obese")
        print("try to reduce your weight")
else:
    print("Enter Valid Input")