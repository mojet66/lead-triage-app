import pandas as pd

# CREATING KEYWORDS
# Company Fit Kewords
FIT_SIGNALS = {
    "marketing agency": 10,
    "performance marketing": 10,
    "media buying": 10,
    "lead generation": 8,
    "appointment setting": 8,
    "email marketing": 8,
    "content agency": 8,
    "automation": 6
}

# Intent Keywords
INTENT_SIGNALS = {
    "very interested": 30,
    "want it automated": 25,
    "automated end to end": 30,
    "looking into automating": 15,
    "interested in automating": 15,
    "exploring automation": 10,
    "asked about pricing": 20,
    "requested pricing": 20,
    "book a demo": 25,
    "booked demo": 30,
    "needs automation": 20
}

# Readiness Keywords
READINESS_SIGNALS = {
    "budget approved": 15,
    "ready to pilot": 15,
    "start asap": 15,
    "start this month": 15,
    "start next month": 10,
    "next two weeks": 15,
    "decision this month": 10,
    "keen to move fast": 10,
    "budget available": 10
}

# Authority Keywords
AUTHORITY_SIGNALS = {
    "i make the call": 10,
    "decision is mine": 10,
    "founder": 7,
    "owner": 7,
    "ceo": 7,
    "partner": 7,
    "director": 5
}

# Hard Disqualifying Keywords
DISQUALIFY_SIGNALS = [
    "not looking to buy",
    "looking for a role",
    "job seeker",
    "student",
    "university project",
    "just learning",
    "click here to claim",
    "won $1,000,000",
    "not a direct buyer"
]

# PHRASE SCANNER
def find_matching_signals(text, signal_dictionary):
    """
    Return every matching phrase found in the text.
    """
    if pd.isna(text):
        return []

    text = text.lower()

    matches = []

    for phrase, score in signal_dictionary.items():
        if phrase in text:
            matches.append((phrase, score))

    return matches

# CALC CATEGORY SCORE
def calculate_category_score(text, signal_dictionary, maximum_score):
    """
    Calculate a category score while respecting a maximum.
    """
    matches = find_matching_signals(text, signal_dictionary)

    total = sum(score for _, score in matches)

    return min(total, maximum_score), matches

# CHECK FOR DISQUALIFICATION
def has_disqualifying_signal(text):
    """
    Return the first disqualifying phrase found.
    """
    if pd.isna(text):
        return None

    text = text.lower()

    for phrase in DISQUALIFY_SIGNALS:
        if phrase in text:
            return phrase

    return None

# QUALIFY LEAD
def qualify_lead(lead):
    """
    Analyse one lead and return its score, recommendation,
    matched signals and disqualification reason.
    """

    notes = lead["notes"] if pd.notna(lead["notes"]) else ""
    title = lead["title"] if pd.notna(lead["title"]) else ""
    company = lead["company"] if pd.notna(lead["company"]) else ""

    # Combine multiple text fields into one searchable profile
    profile_text = f"{notes} {title} {company}".lower()

    # Step 1: Check hard disqualification first
    disqualify_reason = has_disqualifying_signal(profile_text)

    if disqualify_reason:
        return {
            "fit_score": 0,
            "intent_score": 0,
            "readiness_score": 0,
            "authority_score": 0,
            "total_score": 0,
            "recommendation": "Disqualify",
            "matched_signals": "",
            "disqualify_reason": disqualify_reason
        }

    matched_signals = []

    # Fit score
    fit_score, fit_matches = calculate_category_score(
        profile_text,
        FIT_SIGNALS,
        25
    )

    matched_signals.extend(
        phrase for phrase, _ in fit_matches
    )

    # Employee bonus
    employees = lead["employees"]

    if pd.notna(employees):
        if employees >= 100:
            fit_score += 10
            matched_signals.append("100+ employees")

        elif employees >= 50:
            fit_score += 8
            matched_signals.append("50+ employees")

        elif employees >= 20:
            fit_score += 5
            matched_signals.append("20+ employees")    


    fit_score = min(fit_score, 25)

    # Intent
    intent_score, intent_matches = calculate_category_score(
        profile_text,
        INTENT_SIGNALS,
        30
    )

    matched_signals.extend(
        phrase for phrase, _ in intent_matches
    )

    # Readiness
    readiness_score, readiness_matches = calculate_category_score(
        profile_text,
        READINESS_SIGNALS,
        30
    )

    matched_signals.extend(
        phrase for phrase, _ in readiness_matches
    )

    # Budget bonus
    budget = lead["monthly_budget"]

    if pd.notna(budget):
        if budget >= 10000:
            readiness_score += 10
            matched_signals.append("Budget 10k+")

        elif budget >= 5000:
            readiness_score += 5
            matched_signals.append("Budget 5k+")

    readiness_score = min(readiness_score, 30)

    # Authority
    authority_score, authority_matches = calculate_category_score(
        profile_text,
        AUTHORITY_SIGNALS,
        10
    )

    matched_signals.extend(
        phrase for phrase, _ in authority_matches
    )

    data_quality_score = 0

    if lead["valid_email"]:
        data_quality_score += 2

    if pd.notna(lead["website"]):
        data_quality_score += 1

    if pd.notna(lead["company"]):
        data_quality_score += 2

    
    total_score = (
        fit_score
        + intent_score
        + readiness_score
        + authority_score
        + data_quality_score
    )

    # Recommendation
    if total_score >= 80:
        recommendation = "Contact Now"

    elif total_score >= 50:
        recommendation = "Nurture"

    else:
        recommendation = "Disqualify"

    return {
        "fit_score": fit_score,
        "intent_score": intent_score,
        "readiness_score": readiness_score,
        "authority_score": authority_score,
        "total_score": total_score,
        "recommendation": recommendation,
        "matched_signals": ", ".join(sorted(set(matched_signals))),
        "signal_count": len(set(matched_signals)),
        "disqualify_reason": ""
    }

