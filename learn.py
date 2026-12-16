# Learning cs50
# naming convetion:
# start only with _,and A-Z or a-z
# no special characters in the starting and the middle of name
name = input("What's your name?: ")
# strip methos in python for removing white space and Capitolizing the first letter our name
name = name.strip().title()
first, last = name.split(" ")
print(f"Hello, {first}")
