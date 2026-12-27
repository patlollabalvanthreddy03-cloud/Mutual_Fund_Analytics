
import pandas as pd

def recommend_funds(risk_profile, data_path="data/processed/"):
    """
    Recommend mutual funds based on an investor's risk profile.
    This is an educational, rule-based screening tool.
    """

    valid_profiles = {
        "Low": ["Low"],
        "Moderate": ["Low", "Moderate", "Moderately High"],
        "High": ["Moderate", "Moderately High", "High", "Very High"]
    }

    if risk_profile not in valid_profiles:
        raise ValueError("Choose Low, Moderate, or High risk profile.")

    funds = pd.read_csv(data_path + "07_scheme_performance.csv")

    recommendations = funds[
        funds["risk_grade"].isin(valid_profiles[risk_profile])
    ].copy()

    recommendations = recommendations.sort_values(
    by=["return_3yr_pct", "expense_ratio_pct"],
    ascending=[False, True]
)

    columns = [
        "amfi_code",
        "scheme_name",
        "risk_grade",
        "return_3yr_pct",
        "sharpe_ratio",
        "expense_ratio_pct"
    ]

    return recommendations[columns].head(5)


if __name__ == "__main__":
    profile = input("Enter risk profile (Low/Moderate/High): ").strip().title()

    try:
        result = recommend_funds(profile)
        print("\nTop 5 Fund Recommendations:\n")
        print(result.to_string(index=False))
    except ValueError as error:
        print(error)
