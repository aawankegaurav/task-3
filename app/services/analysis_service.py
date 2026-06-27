import json


def get_msme(msme_id: int):

    with open("data/msme_data.json", "r") as file:
        data = json.load(file)

    for msme in data:
        if msme["msme_id"] == msme_id:
            return msme

    return None


def calculate_cash_flow(msme):

    return msme["monthly_income"] - msme["monthly_expense"]