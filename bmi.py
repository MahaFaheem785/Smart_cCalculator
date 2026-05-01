def calculate_bmi(height_feet, weight_kg):
    meters = height_feet * 0.3048
    if meters <= 0:
        raise ValueError("Height must be greater than zero")
    return weight_kg / meters**2


def bmi_category(BMI):
    if BMI < 18.5:
        return "Underweight"
    elif BMI <= 25:
        return "Normal"
    elif BMI <= 30:
        return "Overweight"
    else:
        return "Obese"


# Legacy alias for compatibility
bmi_cateegory = bmi_category







