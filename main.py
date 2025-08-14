from datetime import datetime
from utils.helper import Helper

def main():
    while True:
        date = input("Enter a date (YYYY-MM-DD): ").strip()
        try:
            date = datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format or value.")
            continue

        age = Helper.calculateAge(date)
        print(f"Your age is: {age}")

if __name__ == "__main__":
    main()