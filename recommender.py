
import pandas as pd


def recommend_funds(risk_profile, data_path="data/processed/"):
    """
    Return the top 3 funds matching the selected risk grade,
    ranked by historical Sharpe ratio.
    """

    valid_profiles = ["Low", "Moderate", "High"]

    risk_profile = risk_profile.strip().title()

    if risk_profile not in valid_profiles:
        raise ValueError("Choose Low, Moderate, or High.")

    funds = pd.read_csv(
        data_path + "07_scheme_performance.csv"
    )

    recommendations = funds[
        funds["risk_grade"].str.strip().str.title()
        == risk_profile
    ].copy()

    recommendations = recommendations.sort_values(
        by="sharpe_ratio",
        ascending=False
    )

    columns = [
        "amfi_code",
        "scheme_name",
        "risk_grade",
        "sharpe_ratio",
        "return_3yr_pct",
        "expense_ratio_pct"
    ]

    return recommendations[columns].head(3)


if __name__ == "__main__":
    profile = input(
        "Enter risk profile (Low/Moderate/High): "
    )

    try:
        result = recommend_funds(profile)

        print("\nTop 3 Fund Recommendations:\n")
        print(result.to_string(index=False))

    except ValueError as error:
        print(error)
