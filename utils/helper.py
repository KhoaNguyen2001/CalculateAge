from datetime import datetime

# -------------------------
# Functions to calculate age
# -------------------------
def calculate_age_as_years(birthdate: datetime) -> int:
    today = datetime.now()
    age_in_years = today.year - birthdate.year
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age_in_years -= 1
    return age_in_years

def calculate_age_as_months(birthdate: datetime) -> int:
    today = datetime.now()
    age_in_months = (today.year - birthdate.year) * 12 + (today.month - birthdate.month)
    if today.day < birthdate.day:
        age_in_months -= 1
    return age_in_months

def calculate_age_as_days(birthdate: datetime) -> int:
    today = datetime.now()
    return (today - birthdate).days


# -------------------------
# Class Helper
# -------------------------
class Helper:
    @staticmethod
    def calculateAge(birthdate: datetime, prop: str) -> int:
        funcs = {
            "year": calculate_age_as_years,
            "month": calculate_age_as_months,
            "day": calculate_age_as_days
        }
        try:
            return funcs[prop](birthdate)
        except KeyError:
            raise ValueError("Invalid property. Use 'year', 'month', or 'day'.")
