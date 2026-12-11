user_profiles = {}

def create_user_profile():

    user_id = input("Enter User ID: ")

    if user_id in user_profiles:
        print("User ID already exists!")

    else:
        name = input("Enter Your Name: ")
        email = input("Enter Your Email: ")

        user_profiles [user_id] = {
            "name": name,
            "email": email
        }

        print("User Profile Created Successfully!")


# View User Profile
def view_user_profile():

    user_id = input("Enter User ID: ")

    if user_id in user_profiles:

        print("\n----- USER PROFILE -----")
        print("User ID:", user_id)
        print("Name:", user_profiles[user_id]["name"])
        print("Email:", user_profiles[user_id]["email"])

    else:
        print("User Profile Not Found!")
