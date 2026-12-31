
def calculate_bmi(weight, height):
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be greater than zero.")

    return weight / (height ** 2)


def classify_bmi(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def run_beginner_calculator():

    print("\n================================")
    print("       BMI CALCULATOR")
    print("       iNeubytes Internship")
    print("================================")

    try:
        weight = float(input("Enter weight in kilograms: "))
        height = float(input("Enter height in metres: "))

        bmi = calculate_bmi(weight, height)
        category = classify_bmi(bmi)

        print("\n---------- RESULT ----------")
        print(f"BMI Value : {bmi:.2f}")
        print(f"Category  : {category}")
        print("----------------------------")

    except ValueError as error:
        print(f"\nInput Error: {error}")


if __name__ == "__main__":
    run_beginner_calculator()
