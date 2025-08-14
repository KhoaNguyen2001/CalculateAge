from datetime import datetime

class Helper:
    @staticmethod
    def get_year(date: datetime) -> int:
        return date.year

    @staticmethod
    def validate_date(year: int, month: int, day: int) -> bool:
        try:
            datetime(year, month, day)
            return True
        except ValueError:
            return False

    @staticmethod
    def validate_birthdate(date_str: str) -> bool:
        try:
            parts = date_str.split('-')
            if len(parts) != 3:
                return False
            year, month, day = map(int, parts)
            return Helper.validate_date(year, month, day)
        except Exception:
            return False

    @staticmethod
    def get_birthdate_input() -> str:
        user_input = input("Please enter your birthdate (YYYY-MM-DD): ").strip()
        if not user_input:
            print("Input cannot be empty.")
            return ""
        if Helper.validate_birthdate(user_input):
            return user_input
        print("Invalid date format or value.")
        return ""

    @staticmethod
    def calculate_age(birth_year: int) -> int:
        current_year = Helper.get_year(datetime.now())
        return current_year - birth_year
