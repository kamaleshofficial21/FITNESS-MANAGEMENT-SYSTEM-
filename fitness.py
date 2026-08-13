# fitness.py

from data import Member, Workout, members


# ---------------- Register Member ----------------
def register_member():
    print("\n===== Register Member =====")

    member_id = input("Enter Member ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    height = float(input("Enter Height (cm): "))
    weight = float(input("Enter Weight (kg): "))
    username = input("Create Username: ")
    password = input("Create Password: ")

    # Check if username already exists
    for member in members:
        if member.username == username:
            print("Username already exists!")
            return

    new_member = Member(
        member_id,
        name,
        age,
        gender,
        height,
        weight,
        username,
        password
    )

    members.append(new_member)
    print("\nMember Registered Successfully!")


# ---------------- Login ----------------
def login():
    print("\n===== Member Login =====")

    username = input("Username: ")
    password = input("Password: ")

    for member in members:
        if member.username == username and member.password == password:
            print(f"\nWelcome, {member.name}!")
            return member

    print("Invalid Username or Password!")
    return None


# ---------------- Add Workout ----------------
def add_workout(member):
    print("\n===== Add Workout =====")

    workout_name = input("Workout Name: ")
    duration = int(input("Duration (minutes): "))
    calories = int(input("Calories Burned: "))

    workout = Workout(workout_name, duration, calories)
    member.workouts.append(workout)

    print("Workout Added Successfully!")


# ---------------- View Workouts ----------------
def view_workouts(member):
    print("\n===== Workout History =====")

    if len(member.workouts) == 0:
        print("No workouts found.")
        return

    for i, workout in enumerate(member.workouts, start=1):
        print(f"\nWorkout {i}")
        workout.display()


# ---------------- BMI Calculator ----------------
def calculate_bmi(member):
    height_in_meter = member.height / 100
    bmi = member.weight / (height_in_meter ** 2)

    print("\n===== BMI RESULT =====")
    print(f"BMI : {bmi:.2f}")

    if bmi < 18.5:
        print("Status : Underweight")
    elif bmi < 25:
        print("Status : Normal Weight")
    elif bmi < 30:
        print("Status : Overweight")
    else:
        print("Status : Obese")


# ---------------- Fitness Report ----------------
def fitness_report(member):
    print("\n========== FITNESS REPORT ==========")

    print(f"Name : {member.name}")
    print(f"Age  : {member.age}")

    total_calories = 0

    for workout in member.workouts:
        total_calories += workout.calories

    print(f"Total Workouts : {len(member.workouts)}")
    print(f"Calories Burned : {total_calories}")

    height = member.height / 100
    bmi = member.weight / (height ** 2)

    print(f"BMI : {bmi:.2f}")

    print("====================================")