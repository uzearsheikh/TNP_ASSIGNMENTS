#UZEAR SHEIKH
#ENROLL NO - 0157AL231219

students = {}
logged = None

def register():
    print("Registration ")
    
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    name = input("Enter Full Name: ")
    age = input("Enter Age: ")
    gender = input("Enter Gender: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")
    address = input("Enter Address: ")
    course = input("Enter Course: ")
    roll_no = input("Enter Roll Number: ")

    students[username] = {
        "password": password,
        "name": name,
        "age": age,
        "gender": gender,
        "email": email,
        "phone": phone,
        "address": address,
        "course": course,
        "roll_no": roll_no
    }
    print(f"{username} registered successfully")
    main()

def login():
    global logged
    if logged:
        print("You are already logged in.")
        main()

    username = input("Enter Username:")
    password = input("Enter Password")

    if username in students and students[username]["password"] == password:
        logged = username
        print(f"Welcome {students[username]['name']} Login successful")
    else:
        print("Invalid credentials")
    main()

def show_profile():
    if not logged:
        print("Please login first")
    else:
        print("Profile ")
        for key, value in students[logged].items():
            if key != "password":
                print(f"{key.capitalize()}: {value}")
    main()

def update_profile():
    if not logged:
        print("\nPlease login first")
    else:
        print(" Update Profile")
        user_data = students[logged]
        for key in user_data:
            if key == "password":
                continue
            new_value = input(f"Enter new {key} (leave blank to keep '{user_data[key]}'):")
            if new_value.strip():
                user_data[key] = new_value
        print("Profile updated successfully!")
    main()

def logout():
    global logged
    if not logged:
        print("No user is logged in.")
    else:
        print(f"{students[logged]['name']} logged out successfully")
        logged= None
    main()

def terminate():
    print("Exiting ")
   
    exit()

def main():
    print("Student System")
    response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Logout
        6. Main Menu
        7. Exit

        Select option (1-7): ''')

    if response == '1':
        register()
    elif response == '2':
        login()
    elif response == '3':
        show_profile()
    elif response == '4':
        update_profile()
    elif response == '5':
        logout()
    elif response == '6':
        main()
    elif response == '7':
        terminate()
    else:
        print("Invalid credentials ")
        main()


main()
