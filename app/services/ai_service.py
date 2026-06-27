def generate_summary(msme, score):

    if score >= 85:
        return (
            f"{msme['business_name']} has excellent financial health. "
            "The business demonstrates strong cash flow, healthy GST turnover, "
            "good digital payment activity, and stable operations. "
            "It is well-positioned for higher loan eligibility."
        )

    elif score >= 70:
        return (
            f"{msme['business_name']} has good financial stability. "
            "The business is performing well, but improving cash flow "
            "and maintaining a higher average bank balance could increase "
            "its financial health score."
        )

    return (
        f"{msme['business_name']} has a weak financial profile. "
        "Reducing expenses, increasing revenue, and improving repayment "
        "history can strengthen its credit readiness."
    )