def validate_name(name):
    return name.strip() != ""


def validate_units(units):
    return units > 0


def validate_score(score):
    return 0 <= score <= 100


def validate_attendance(att):
    return 0 <= att <= 100


def validate_fees(value):
    return value >= 0