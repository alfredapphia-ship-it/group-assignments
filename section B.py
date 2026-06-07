print("percentage mark should be between 0 and 100")
mark = int(input("Enter percentage mark: "))
if mark < 0 or mark > 100:
    print("Invalid mark. Please try again")
else:
    print(f"mark recorded: {mark}")