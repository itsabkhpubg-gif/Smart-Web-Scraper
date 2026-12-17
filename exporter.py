
import os

def export_data(df):

    print("Starting Data Export...")

    # Create data folder if it doesn't exist
    os.makedirs("data", exist_ok=True)

    # Export CSV file
    df.to_csv(
        "data/cleaned_data.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Export Excel file
    df.to_excel(
        "data/cleaned_data.xlsx",
        index=False
    )

    print("CSV file exported successfully!")
    print("Excel file exported successfully!")
    print("All files saved in the data folder.")
