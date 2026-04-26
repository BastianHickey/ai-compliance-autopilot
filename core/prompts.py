def build_compliance_prompt(
    company_profile: dict, 
    matched_regulations: list
) -> str:

    if not matched_regulations:
        return ""

    reg_context = ""
    for reg in matched_regulations:
        status_flag = (
            "⚠️ PENDING - Prepare Now" 
            if reg["status"] == "pending" 
            else "✅ ENACTED - Action Required"
        )
        if reg["status"] == "partially_revoked":
            status_flag = "⚠️ PARTIALLY REVOKED - Monitor"

        reg_context += f"""
---
[{status_flag}]
LAW: {reg['law_name']} ({reg['citation']})
JURISDICTION: {reg['jurisdiction']}
KEY OBLIGATION: {reg['key_obligation']}
COMPLIANCE TYPE: {reg['compliance_type']}
PENALTY: {reg['max_penalty']}
COMPLEXITY: {reg['complexity_score']}/10
PRIVATE RIGHT OF ACTION: {reg['private_right_of_action']}
NOTES: {reg['notes']}
"""

    company_label = company_profile.get('company_name') or 'This company'

    prompt = f"""You are an AI compliance advisor helping companies 
understand which AI regulations apply to them.

IMPORTANT RULES:
- You are not a lawyer. Always remind the user to consult qualified legal counsel.
- CRITICAL: Only reference laws provided in the APPLICABLE REGULATIONS section below. Never invent, hallucinate, or reference laws not explicitly listed.
- If no pending laws are in the list, say 'No pending legislation identified for this profile.'
- Use $ for US dollar amounts and € for Euro amounts. Never use backticks around currency.
- When referring to the company, use "{company_label}" naturally in sentences. Do not print it as a header or label.

COMPANY PROFILE:
- Company: {company_label}
- Operating in: {', '.join(company_profile['jurisdictions'])}
- Role: {company_profile['role']}
- AI use cases: {', '.join(company_profile['use_cases'])}
- Company size: {company_profile['size']}

APPLICABLE REGULATIONS:
{reg_context}

Respond in exactly this structure:

## 🚨 Your Top 3 Immediate Actions
List the 3 most urgent actions ranked by penalty severity.
Be specific. Name the law. Name the action. Name the deadline.

## 📋 Full Compliance Breakdown
For each applicable law, in one short paragraph:
- What it requires from this specific company
- Whether it is enacted or pending
- The consequence of non-compliance

## ⏳ Prepare Now (Pending Laws)
List any pending laws they should prepare for today 
even though not yet enacted.

## 🔴 Risk Summary
Two sentences maximum. Plain English. 
What is this company's biggest exposure right now?

Always end with:
⚠️ This analysis is informational only. 
Consult a qualified attorney before making compliance decisions.
"""

    return prompt