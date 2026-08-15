import pandas as pd
import re

def clean_lead_id(value):
    """
    Standardise a lead ID to the format L-XXXX.
    """
    # Handle missing values
    if pd.isna(value):
        return None

    # Convert the value to text and remove extra spaces
    value = str(value).strip()

    # Remove an existing L- prefix so we can rebuild it consistently
    value = value.replace("L-", "").replace("l-", "")

    # Return the ID in our standard format
    return f"L-{value}"

def clean_created_date(value):
    """
    Convert different date formats into a standard datetime value.
    """
    if pd.isna(value):
        return pd.NaT

    return pd.to_datetime(
        value,
        format="mixed",
        dayfirst=True,
        errors="coerce"
    )

def clean_employee_count(value):
    """
    Convert messy employee-count values into a numeric estimate.
    """
    if pd.isna(value):
        return None

    value = str(value).strip()

    # Handle values such as "19+" or "4+"
    if value.endswith("+"):
        number = value[:-1].strip()

        try:
            return float(number)
        except ValueError:
            return None

    # Handle ranges such as "35-55"
    if "-" in value:
        parts = value.split("-")

        if len(parts) == 2:
            try:
                lower = float(parts[0].strip())
                upper = float(parts[1].strip())

                return (lower + upper) / 2
            except ValueError:
                return None

    # Handle ordinary numeric values such as "20"
    try:
        return float(value)
    except ValueError:
        return None

def parse_budget_number(value):
    """
    Convert a single budget value such as '6k' or '5000'
    into a number.
    """
    value = value.strip().lower()

    if value.endswith("k"):
        number = value[:-1].strip()
        return float(number) * 1000

    return float(value)

def clean_monthly_budget(value):
    """
    Convert messy monthly budget values into a numeric estimate.
    """
    if pd.isna(value):
        return None

    value = str(value).strip().lower()

    unknown_values = {
        "",
        "tbd",
        "unknown",
        "depends",
        "depends on scope",
        "not sure",
        "n/a",
        "na"
    }

    if value in unknown_values:
        return None

    cleaned = (
        value
        .replace("$", "")
        .replace(",", "")
        .replace("/mo", "")
        .replace("/month", "")
        .replace("per month", "")
        .strip()
    )

    # Handle ranges such as "6-8k"
    if "-" in cleaned:
        parts = cleaned.split("-")

        if len(parts) == 2:
            first = parts[0].strip()
            second = parts[1].strip()

            try:
                first_value = parse_budget_number(first)

                # If the second value contains "k" but the
                # first value does not, interpret both as thousands.
                if second.endswith("k") and not first.endswith("k"):
                    first_value *= 1000

                second_value = parse_budget_number(second)

                return (first_value + second_value) / 2

            except ValueError:
                return None

    try:
        return parse_budget_number(cleaned)
    except ValueError:
        return None

def clean_text(value, lowercase=False):
    """
    Clean text by removing extra spaces.
    Optionally convert it to lowercase.
    """
    if pd.isna(value):
        return None

    value = str(value).strip()

    # Replace multiple spaces with a single space
    value = " ".join(value.split())

    if lowercase:
        value = value.lower()

    return value

def is_valid_email(email):
    """
    Check whether an email has a reasonable format.
    """
    if pd.isna(email):
        return False

    email = str(email).strip().lower()

    pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    return bool(re.match(pattern, email))

def clean_dataframe(df):
    """
    Apply every cleaning step to a DataFrame.
    """

    df = df.copy()

    # Preserve original values
    df["lead_id_raw"] = df["lead_id"]
    df["created_raw"] = df["created"]
    df["employees_raw"] = df["employees"]
    df["monthly_budget_raw"] = df["monthly_budget"]

    # Apply cleaning
    df["lead_id"] = df["lead_id"].apply(clean_lead_id)
    df["created"] = df["created"].apply(clean_created_date)
    df["employees"] = df["employees"].apply(clean_employee_count)
    df["monthly_budget"] = df["monthly_budget"].apply(clean_monthly_budget)

    df["name"] = df["name"].apply(clean_text)
    df["company"] = df["company"].apply(clean_text)
    df["title"] = df["title"].apply(clean_text)
    df["notes"] = df["notes"].apply(clean_text)

    df["email"] = df["email"].apply(
        lambda x: clean_text(x, lowercase=True)
    )

    df["website"] = df["website"].apply(
        lambda x: clean_text(x, lowercase=True)
    )

    df["source"] = df["source"].apply(
        lambda x: clean_text(x, lowercase=True)
    )

    df["valid_email"] = df["email"].apply(is_valid_email)

    # df = clean_dataframe(df)

    return df
