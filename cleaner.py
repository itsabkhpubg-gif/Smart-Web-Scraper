
import pandas as pd

def clean_books(books_data):

    print("Starting Data Cleaning...")

    df = pd.DataFrame(books_data)

    print("Original Records:", len(df))

    # Check duplicate titles
    duplicate_count = df.duplicated(
        subset=["Title"]
    ).sum()

    print("Duplicate Titles:", duplicate_count)

    # Remove duplicates
    df.drop_duplicates(
        subset=["Title"],
        inplace=True
    )

    print("After Duplicate Removal:", len(df))

    # Clean text
    df["Title"] = df["Title"].str.strip()
    df["Availability"] = df["Availability"].str.strip()

    # Clean prices
    df["Price"] = (
        df["Price"]
        .str.replace("Â", "", regex=False)
        .str.replace("£", "", regex=False)
        .str.strip()
        .astype(float)
    )

    # Convert ratings
    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    df["Rating"] = df["Rating"].map(rating_map)

    print("Missing Values:")
    print(df.isnull().sum())

    df.dropna(inplace=True)

    print("Final Clean Records:", len(df))

    return df
