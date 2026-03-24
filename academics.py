def calculate_average(scores):
    return sum(scores) / len(scores)


def determine_grade(avg):

    if avg >= 70:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 50:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"


def determine_risk(avg):

    if avg >= 60:
        return "Low"
    elif avg >= 50:
        return "Moderate"
    else:
        return "High"


def calculate_fee_balance(total_fees, amount_paid):
    return total_fees - amount_paid