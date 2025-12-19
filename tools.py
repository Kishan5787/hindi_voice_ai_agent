def check_eligibility(age, income):
    schemes = []

    if age >= 18 and income <= 250000:
        schemes.append("प्रधानमंत्री आवास योजना")

    if age >= 18 and income <= 500000:
        schemes.append("आयुष्मान भारत योजना")

    return schemes


def scheme_details(scheme_name):
    details = {
        "प्रधानमंत्री आवास योजना": "घर बनाने के लिए सरकारी सहायता",
        "आयुष्मान भारत योजना": "₹5 लाख तक का मुफ्त इलाज"
    }
    return details.get(scheme_name, "इस योजना की जानकारी उपलब्ध नहीं है")

def scheme_steps(scheme_name):
    steps = {
        "प्रधानमंत्री आवास योजना": (
            "1) आधार कार्ड तैयार रखें, "
            "2) आय प्रमाण पत्र बनवाएं, "
            "3) PMAY की आधिकारिक वेबसाइट पर जाएं, "
            "4) आवेदन फॉर्म भरकर सबमिट करें"
        )
    }
    return steps.get(scheme_name, "इस योजना के चरण उपलब्ध नहीं हैं")
