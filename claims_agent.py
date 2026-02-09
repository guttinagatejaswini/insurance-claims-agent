import json

def read_fnol_file(file_path):
    with open(file_path, "r") as file:
        return file.read()

def extract_fields(text):
    fields = {
        "Policy Number": None,
        "Policyholder Name": None,
        "Effective Dates": None,
        "Incident Date": None,
        "Incident Time": None,
        "Incident Location": None,
        "Description": None,
        "Claimant": None,
        "Third Parties": None,
        "Contact Details": None,
        "Asset Type": None,
        "Asset ID": None,
        "Estimated Damage": None,
        "Claim Type": None,
        "Attachments": None,
        "Initial Estimate": None
    }

    for line in text.split("\n"):
        for key in fields:
            if line.startswith(key):
                fields[key] = line.split(":", 1)[1].strip()

    return fields

def find_missing_fields(extracted_fields):
    mandatory_fields = [
        "Policy Number",
        "Policyholder Name",
        "Incident Date",
        "Claim Type",
        "Estimated Damage",
        "Attachments",
        "Initial Estimate"
    ]

    missing = []
    for field in mandatory_fields:
        if not extracted_fields.get(field):
            missing.append(field)

    return missing

def decide_routing(fields, missing_fields):
    description = (fields.get("Description") or "").lower()

    if missing_fields:
        return "Manual Review", "One or more mandatory fields are missing."

    if any(word in description for word in ["fraud", "inconsistent", "staged"]):
        return "Investigation Flag", "Suspicious keywords found in the incident description."

    if (fields.get("Claim Type") or "").lower() == "injury":
        return "Specialist Queue", "Injury-related claims require specialist handling."

    try:
        if int(fields.get("Estimated Damage")) < 25000:
            return "Fast-track", "Low estimated damage qualifies for fast-track processing."
    except:
        pass

    return "Standard Review", "Claim does not meet fast-track or special routing criteria."

def process_claim(file_path):
    text = read_fnol_file(file_path)
    extracted_fields = extract_fields(text)
    missing_fields = find_missing_fields(extracted_fields)
    route, reason = decide_routing(extracted_fields, missing_fields)

    result = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reason
    }

    return result

if __name__ == "__main__":
    input_file = "../data/fnol_sample1.txt"
    output = process_claim(input_file)

    print(json.dumps(output, indent=2))
