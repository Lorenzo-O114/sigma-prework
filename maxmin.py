user = input("Input a list of numbers separated by commas \n")
userlist = user.split(',')
for i in range(len(userlist)):
    userlist[i] = int(userlist[i])

small = userlist[0]
big = userlist[0]
for i in userlist:
    if i < small:
        small = i
    if i > big:
        big = i
result = [small, big]

print(result)
