# main.py

from fitness import (
    register_member,
    login,
    add_workout,
    view_workouts,
    calculate_bmi,
    fitness_report
)


def member_menu(member):
    while True:
        print("\n==============================")
        print(" FITNESS MANAGEMENT SYSTEM")
        print("==============================")
        print("1. View Profile")
        print("2. Add Workout")
        print("3. View Workouts")
        print("4. Calculate BMI")
        print("5. Fitness Report")
        print("6. Logout")

        choice = input("Enter your choice: ")

        if choice == "1":
            member.show_profile()

        elif choice == "2":
            add_workout(member)

        elif choice == "3":
            view_workouts(member)

        elif choice == "4":
            calculate_bmi(member)

        elif choice == "5":
            fitness_report(member)

        elif choice == "6":
            print("Logged out successfully!")
            break

        else:
            print("Invalid choice. Please try again.")


def main():
    while True:
        print("\n===================================")
        print("   FITNESS MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_member()

        elif choice == "2":
            member = login()

            if member is not None:
                member_menu(member)

        elif choice == "3":
            print("\nThank you for using the Fitness Management System!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()