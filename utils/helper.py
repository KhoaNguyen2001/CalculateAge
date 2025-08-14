from datetime import datetime

class Helper:
    @staticmethod
    def calculateAgeAsYears(birthdate: datetime) -> int:
        today = datetime.now()
        age = today.year - birthdate.year
        if today.month < birthdate.month or (today.month == birthdate.month and today.day < birthdate.day):
            age -= 1
        return age
    
    @staticmethod
    def calculateAgeAsMonths(birthdate: datetime) -> int:
        today = datetime.now()
        age_in_months = (today.year - birthdate.year) * 12 + (today.month - birthdate.month)
        if today.day < birthdate.day:
            age_in_months -= 1
        return age_in_months

    @staticmethod
    def calculateAgeAsDays(birthdate: datetime) -> int:
        today = datetime.now()
        age_in_days = (today - birthdate).days
        return age_in_days