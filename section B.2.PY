while True:
    try:
        # 1. Get input and immediately try to turn it into a number
        user_input = input("Enter a percentage mark (0-100): ")
        mark = int(user_input)

        # 2. Check if the number is in the valid range
        if 0 <= mark <= 100:
            print(f"Mark recorded: {mark}")
            break  # This is the "Exit Door" - it only opens if the mark is valid
        else:
            print("Invalid mark. The number must be between 0 and 100.")
            
    except ValueError:
        # 3. This runs if the user types words instead of numbers
        print("Error: Please enter a numeric value (e.g., 85), not text.")

print("Program finished successfully.")