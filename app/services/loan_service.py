def loan(score):

    if score >= 85:
        return {
            "eligible": True,
            "amount": 2000000
        }

    if score >= 70:
        return {
            "eligible": True,
            "amount": 1000000
        }

    return {
        "eligible": False,
        "amount": 0
    }