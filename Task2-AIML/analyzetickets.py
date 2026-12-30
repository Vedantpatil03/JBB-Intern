
import pandas as pd
from pathlib import Path


DATA_DIR = Path(__file__).resolve().parent / "data"
CSV_FILE = DATA_DIR / "support_tickets.csv"


def load_tickets():
    """Load support tickets from CSV."""

    if not CSV_FILE.exists():
        raise FileNotFoundError(
            "CSV file not found. Run generate_tickets.py first."
        )

    return pd.read_csv(CSV_FILE)


def analyze_by_category(df):
    """Summarize tickets by category."""

    return df["Category"].value_counts()


def analyze_by_urgency(df):
    """Summarize tickets by urgency."""

    return df["Urgency"].value_counts().reindex(
        ["High", "Medium", "Low"], fill_value=0
    )


def analyze_category_urgency(df):
    """Summarize urgency distribution across categories."""

    return pd.crosstab(
        df["Category"],
        df["Urgency"],
        margins=True,
        margins_name="Total"
    )


def validate_data(df):
    """Validate generated support ticket data."""

    assert len(df) == 50, "Expected exactly 50 tickets"
    assert df["Ticket_ID"].is_unique, "Duplicate ticket IDs found"
    assert not df.isnull().any().any(), "Missing values found"
    assert df["Urgency"].isin(["High", "Medium", "Low"]).all()

    print("Data validation passed successfully!")


def main():

    df = load_tickets()

    print("=" * 55)
    print("       SUPPORT TICKET ANALYSIS - JBB INTERNSHIP")
    print("=" * 55)

    validate_data(df)

    print(f"\nTotal Tickets: {len(df)}")

    print("\nFirst 5 Support Tickets:")
    print(df.head().to_string(index=False))

    category_summary = analyze_by_category(df)
    urgency_summary = analyze_by_urgency(df)
    combined_summary = analyze_category_urgency(df)

    print("\nTickets by Category:")
    print(category_summary)

    print("\nTickets by Urgency:")
    print(urgency_summary)

    print("\nCategory-wise Urgency Distribution:")
    print(combined_summary)

    print("\nTickets by Status:")
    print(df["Status"].value_counts())

    print("\nUrgency Percentage:")
    print((urgency_summary / len(df) * 100).round(2))

    # Save analysis results
    category_summary.to_csv(
        DATA_DIR / "category_summary.csv",
        header=["Total_Tickets"]
    )

    urgency_summary.to_csv(
        DATA_DIR / "urgency_summary.csv",
        header=["Total_Tickets"]
    )

    combined_summary.to_csv(
        DATA_DIR / "category_urgency_summary.csv"
    )

    print("\nAnalysis reports saved successfully!")
    print("=" * 55)


if __name__ == "__main__":
    main()
