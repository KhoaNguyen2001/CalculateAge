from utils.helper import Helper
from datetime import datetime

def test_calculate_age():
    assert Helper.calculateAge(datetime(2000, 1, 1), prop="year") == 25
    assert Helper.calculateAge(datetime(1990, 1, 1), prop="year") == 35
    assert Helper.calculateAge(datetime(1980, 1, 1), prop="year") == 45
    print("Year tests passed.")

if __name__ == "__main__":
    test_calculate_age()