from datetime import datetime

def main():
    while True:
        date = input("Enter a date (YYYY-MM-DD): ").strip()
        try:
            date = datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format or value.")
            continue

        year = date.year
        print(f"The year is: {year}")

if __name__ == "__main__":
    main()