def greeting(name, city):
    return(f"Привіт {name}, з міста {city}")

user_name = input("Enter name=> ")
user_city = input("Enter city=> ")
print(greeting(user_name, user_city))
