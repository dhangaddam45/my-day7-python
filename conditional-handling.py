import sys

type = sys.argv[1]

if type == "t2.micro":
   print("it will charge you 2 dollars a day")
elif type == "t2.medium":
   print("it will charge yoy 4 dollars a day")
elif type == "t2.large":
   print("it will charge yoy 8 dollars a day")
else:
   print("please provide a valid instance type")

