
# ASSIGNMENT
# Ask user what physics formula they want to calculate
# user input(a-e)
# Formula 1 - 5


while True:
    print("\nWelcome to Physics Formulas App!")
    print("What physics formula do you want to calculate?")
    print("Choose Below (e.g a - force, d - speed) :")
    print("a. Force")
    print("b. Work")
    print("c. Kinetic Energy")
    print("d. Speed")
    print("e. Pressure")
    print("f. Exit!")

    choice = input("Enter your choice: ").lower()

    if choice == "a":
        mass = float(input("Enter your mass(kg): "))
        acceleration = float(input("Enter your acceleration(m/s²): "))
        force = mass*acceleration
        print(f"{mass}kg  x {acceleration}m/s² = {force}N")
    elif choice == "b":
        force = float(input("Enter your force(N): "))
        distance = float(input("Enter your distance(m): "))
        work = force * distance
        print(f"{force}N x {distance}m = {work}J")
    elif choice == "c":
        half = 0.5
        mass = float(input("Enter your mass(kg): "))
        velocity = float(input("Enter your velocity(m/s): "))
        kin_energy = half * (mass * (velocity**2))
        print(f"{half} x {mass}kg x ({velocity}m/s)² = {kin_energy}J")
    elif choice == "d":
        distance  = float(input("Enter your distance(m): "))
        time = float(input("Enter your time(s): "))
        speed = distance / time
        print(f"{distance}m ÷ {time}s = {speed}m/s")
    elif choice == "e":
        force = float(input("Enter your force(N): "))
        area = float(input("Enter your area(m²): "))
        pressure = force/area
        print(f"{force}N ÷ {area}m² = {pressure}N/m²")
    elif choice == "f":
        print("Exiting App, thank you!")
        break
    else:
        print("Choice does not exist, try again!")




