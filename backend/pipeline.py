import pandas as pd

from cleaning import clean_dataframe
from scoring import qualify_lead

def run_pipeline(input_file, output_file):
    """
    Run the complete lead-triage workflow.
    """

    raw_df = pd.read_csv(input_file)

    df = clean_dataframe(raw_df)

    results = df.apply(
        qualify_lead,
        axis=1
    )

    results_df = pd.DataFrame(results.tolist())

    df = pd.concat(
        [df, results_df],
        axis=1
    )

    df = df.sort_values(
        by="total_score",
        ascending=False
    )

    df.to_csv(
        output_file,
        index=False
    )

    # Create Summary
    summary = {
    "total_leads": int(len(df)),
    "contact_now": int((df["recommendation"] == "Contact Now").sum()),
    "nurture": int((df["recommendation"] == "Nurture").sum()),
    "disqualify": int((df["recommendation"] == "Disqualify").sum()),
    "average_score": float(round(df["total_score"].mean(), 1))
    }

    # Create a preview of the top 10 leads
    top_leads = (
    df[
        ["name", "company", "title", "total_score", "recommendation"]]
    .head(10)
    .fillna("")
    .to_dict(orient="records")
    )

    return {
        "summary": summary,
        "top_leads": top_leads
    }