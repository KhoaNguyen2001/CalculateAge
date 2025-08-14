from datetime import datetime

class Helper:
    @staticmethod
    def getYearNow() -> int:
        return datetime.now().year
