print("--- Mera calculater ---")

num1 = float( input("Pahla number dalein: "))
op = input("Nishan chunein ( +, -,  *, /): ")
num2 = float(input("Dusra number dalein: "))

if op == "+":
    print("Uttar:", num1 + num2)
elif op == "-":
    print("Uttar:", num1 - num2)
elif op == "*":
    print("Uttar:", num1 * num2)
elif op == "/":
    print("Uttar:", num1 / num2)
else:
    print("Galat nishan chuna hai!")
