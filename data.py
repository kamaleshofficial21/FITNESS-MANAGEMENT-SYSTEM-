# data.py

class Member:
    def __init__(self, member_id, name, age, gender, height, weight, username, password):
        self.member_id = member_id
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.username = username
        self.password = password
        self.workouts = []

    def show_profile(self):
        print("\n========== MEMBER PROFILE ==========")
        print(f"Member ID : {self.member_id}")
        print(f"Name      : {self.name}")
        print(f"Age       : {self.age}")
        print(f"Gender    : {self.gender}")
        print(f"Height    : {self.height} cm")
        print(f"Weight    : {self.weight} kg")
        print("====================================")


class Workout:
    def __init__(self, workout_name, duration, calories):
        self.workout_name = workout_name
        self.duration = duration
        self.calories = calories

    def display(self):
        print("------------------------------------")
        print(f"Workout  : {self.workout_name}")
        print(f"Duration : {self.duration} minutes")
        print(f"Calories : {self.calories} kcal")


# List to store all registered members
members = []