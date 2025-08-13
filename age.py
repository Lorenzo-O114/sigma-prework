
current = [11, 8, 2025]
user = input(
    "Input the date you want to calculate from in format DD-MM-YYYY\n")
userlist = user.split('-')
day = int(userlist[0])
month = int(userlist[1])
year = int(userlist[2])

age = current[2] - year
if current[1] < month and current[0] < day:
    age -= 1

print("Age: {}".format(age))
