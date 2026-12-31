
from beginner.beginner_calculator import run_beginner_calculator
from advanced.gui import start_application


def main():

    print("\n================================")
    print("BMI PROJECT")
    print("================================")
    print("1. Beginner - Command Line")
    print("2. Advanced - Desktop GUI")
    print("3. Exit")

    choice = input("\nSelect an option: ").strip()

    if choice == "1":
        run_beginner_calculator()

    elif choice == "2":
        start_application()

    elif choice == "3":
        print("Thank you for using BMI Calculator!")

    else:
        print("Invalid choice. Please select 1, 2 or 3.")


if __name__ == "__main__":
    main()
