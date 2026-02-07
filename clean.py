import pandas as pd
import argparse

def main():
    parser = argparse.ArgumentParser(description="Clean survey data")
    parser.add_argument("input1", help="Path to respondent_contact.csv")
    parser.add_argument("input2", help="Path to respondent_other.csv")
    parser.add_argument("output", help="Path to output cleaned file")
    args = parser.parse_args()

    # Step 1: Read files
    contact = pd.read_csv(args.input1)
    other = pd.read_csv(args.input2)

    # Merge on respondent_id and id
    merged = pd.merge(contact, other, left_on="respondent_id", right_on="id", how="inner")

    # Keep only one ID column
    merged = merged.drop(columns=["id"])

    # Step 2: Drop rows with missing values
    merged = merged.dropna()

    # Step 3: Drop rows where job contains 'insurance' (case-insensitive)
    merged = merged[~merged["job"].str.contains("insurance", case=False, na=False)]

    # Step 4: Save cleaned data
    merged.to_csv(args.output, index=False)
    print("Output shape:", merged.shape)

if __name__ == "__main__":
    main()
