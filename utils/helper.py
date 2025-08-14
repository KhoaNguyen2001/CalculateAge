from datetime import datetime

class Helper:
    @staticmethod
    def calculateAge(birthdate: datetime) -> int:
        today = datetime.now()
        age = today.year - birthdate.year
        if today.month < birthdate.month or (today.month == birthdate.month and today.day < birthdate.day):
            age -= 1
        return age