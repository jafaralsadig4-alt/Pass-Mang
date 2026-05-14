def check_age(age):
    if age < 18:
        raise ValueError()
    print("Good")

while True:
    age = int(input())
    try:
        check_age(age)
    except ValueError:
        print("You're underage")
