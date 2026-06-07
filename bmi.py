def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """
    Calculate the Body Mass Index (BMI).
    """
    bmi_value = weight_kg / (height_m ** 2)
    return round(bmi_value, 2)

# Call the function and print result
bmi_result = calculate_bmi(70, 1.75)
print(f"BMI: {bmi_result:.2f}")
