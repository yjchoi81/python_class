import datetime

name = input("Your Name: ")
email = input("Your Email: ")
birth_year = int(input("What year were you born? "))
current_year = datetime.datetime.now().year

print(f" Hi, {name}")
print(f"Your email address is {email}")
print(current_year)
print(f"You are {current_year-birth_year} yrs old ")
