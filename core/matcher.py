import json
from pathlib import Path

def load_regulations():
    path = Path(__file__).parent.parent / "data" / "regulations.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def match_regulations(company_profile: dict) -> list:
    """
    company_profile expects:
    {
        "jurisdictions": ["Texas", "Illinois"],
        "role": "deployer",
        "use_cases": ["ai_hiring", "high_risk_ai"],
        "size": "large"
    }
    """
    regulations = load_regulations()
    matched = []

    for reg in regulations:

        # Always include federal and EU if relevant triggers match
        always_include = reg["jurisdiction"] in [
            "United States (Federal)", 
            "European Union"
        ]

        jurisdiction_match = (
            reg["jurisdiction"] in company_profile["jurisdictions"]
            or always_include
        )

        if not jurisdiction_match:
            continue

        # Role matching
        role = company_profile["role"]
        applies = reg["applies_to"]

        role_map = {
            "deployer": ["deployer", "deployers", "employers", 
                         "employment_agencies", "any_person",
                         "persons_using_generative_ai",
                         "regulated_occupation_providers",
                         "providers", "distributors", "importers",
                         "product_manufacturers"],
            "developer": ["developer", "developers", "any_person",
                          "providers", "foundation_model_development"],
            "both": ["deployer", "deployers", "developer", "developers",
                     "employers", "employment_agencies", "any_person",
                     "persons_using_generative_ai", "providers",
                     "distributors", "importers", "product_manufacturers",
                     "regulated_occupation_providers"]
        }

        allowed = role_map.get(role, [])
        role_match = any(a in allowed for a in applies)

        if not role_match:
            continue

        # Trigger matching — at least one must match
        trigger_match = any(
            trigger in reg["trigger_conditions"]
            for trigger in company_profile["use_cases"]
        )

        if not trigger_match:
            continue

        # Texas small business exception
        if reg["id"] == "TX-001" and company_profile["size"] == "small":
            reg = reg.copy()
            reg["notes"] = (
                "⚠️ Small business exception may apply. "
                "Verify threshold with legal counsel. " + reg["notes"]
            )

        matched.append(reg)

    # Sort by complexity score descending
    matched.sort(key=lambda x: x["complexity_score"], reverse=True)
    return matched