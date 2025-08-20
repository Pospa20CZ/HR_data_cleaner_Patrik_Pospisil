import pandas as pd
from datetime import datetime

def main():
    df = pd.read_csv("data/employees.csv")
    df = df.dropna(subset=["Name", "Position", "StartDate"])
    df["StartDate"] = pd.to_datetime(df["StartDate"])
    today = datetime.today()
    df["YearsInCompany"] = ((today - df["StartDate"]).dt.days / 365).round(1)
    df.to_csv("data/cleaned_employees.csv", index=False)
    print("✅ Hotovo! Vyčištěná data jsou uložena.")

if __name__ == "__main__":
    main()
