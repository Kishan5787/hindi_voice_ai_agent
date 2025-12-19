from tools import check_eligibility, scheme_details, scheme_steps

def extract_number_hindi(text):
    # digit extraction
    digits = "".join(filter(str.isdigit, text))

    # Hindi word handling
    if "दो" in text and not digits:
        value = 2
    elif digits:
        value = int(digits)
    else:
        return None

    if "लाख" in text:
        value *= 100000
    elif "हज़ार" in text or "हजार" in text:
        value *= 1000

    return value



def agent_process(user_text, memory):
    print("🧠 Planner: processing user input")

    # 🛑 STOP CONDITION
    if any(word in user_text for word in ["नहीं", "बस", "धन्यवाद", "stop", "exit"]):
        memory.update("stop", True)
        return "ठीक है, धन्यवाद। आपकी सहायता करके खुशी हुई।"

    # ✅ YES for APPLICATION STEPS (after details asked)
    if any(word in user_text for word in ["हाँ", "हां", "जी", "yes"]):
        schemes = memory.get("eligible_schemes")
        if schemes and memory.get("asked_for_steps"):
            scheme = schemes[0]
            steps = scheme_steps(scheme)
            return f"{scheme} के आवेदन के चरण इस प्रकार हैं: {steps}"

    # ✅ YES / DETAILS INTENT
    if any(word in user_text for word in ["बताओ", "प्रक्रिया", "जानकारी"]):
        schemes = memory.get("eligible_schemes")
        if schemes:
            scheme = schemes[0]
            details = scheme_details(scheme)
            memory.update("asked_for_steps", True)
            return (
                f"{scheme} की जानकारी: {details}. "
                "क्या आप आवेदन करने के चरण जानना चाहेंगे?"
            )

    # AGE
    if "उम्र" in user_text or "साल" in user_text:
        age = extract_number_hindi(user_text)
        if age:
            memory.update("age", age)
            return f"आपकी उम्र {age} वर्ष दर्ज कर ली गई है"

    # INCOME (explicit)
    if "आय" in user_text or "कमाई" in user_text:
        income = extract_number_hindi(user_text)
        if income:
            memory.update("income", income)
            return f"आपकी वार्षिक आय {income} रुपये दर्ज कर ली गई है"

    # INCOME (implicit)
    if "लाख" in user_text or "हज़ार" in user_text or "हजार" in user_text:
        income = extract_number_hindi(user_text)
        if income:
            memory.update("income", income)
            return f"आपकी वार्षिक आय {income} रुपये मान ली गई है"

    # Evaluator
    age = memory.get("age")
    income = memory.get("income")

    if age is None:
        return "कृपया अपनी उम्र बताइए"

    if income is None:
        return "कृपया अपनी वार्षिक आय बताइए"

    # Tool call
    schemes = check_eligibility(age, income)

    if not schemes:
        memory.update("stop", True)
        return "आप फिलहाल किसी भी सरकारी योजना के लिए पात्र नहीं हैं। धन्यवाद।"

    # Final result
    memory.update("eligible_schemes", schemes)
    memory.update("asked_for_steps", False)

    return (
        "आप इन योजनाओं के लिए पात्र हैं: "
        + " , ".join(schemes)
        + ". क्या आप इनकी पूरी जानकारी या आवेदन प्रक्रिया जानना चाहेंगे?"
    )
