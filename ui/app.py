import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from core.matcher import match_regulations
from core.prompts import build_compliance_prompt
import ollama

st.set_page_config(
    page_title="AI Compliance Autopilot",
    page_icon="⚖️",
    layout="centered"
)

st.title("⚖️ AI Compliance Autopilot")
st.caption(
    "Understand which AI laws apply to your company. "
    "Powered by local AI. Always consult a qualified attorney."
)

st.divider()

with st.form("company_profile"):
    st.subheader("Company Profile")

    company_name = st.text_input(
        "Company name (optional)",
        placeholder="Acme Corp"
    )

    jurisdictions = st.multiselect(
        "Where does your company operate?",
        [
            "Illinois", "Colorado", "California", "Texas",
            "New York City", "New York", "Utah", "Tennessee",
            "Connecticut", "United States (Federal)",
            "European Union"
        ],
        default=["Texas"],
        help="Select all states and regions where you operate"
    )

    role = st.selectbox(
        "Your role in AI deployment",
        ["deployer", "developer", "both"],
        help=(
            "Deployer: you use AI tools built by others. "
            "Developer: you build AI systems. "
            "Both: you build and deploy."
        )
    )

    use_cases = st.multiselect(
        "What are you using AI for?",
        [
            "ai_hiring",
            "video_interviews",
            "high_risk_ai",
            "consequential_decisions",
            "generative_ai",
            "consumer_facing_ai",
            "voice_ai",
            "likeness_ai",
            "government_agency",
            "foundation_model_development",
            "eu_operations",
            "automated_decisions"
        ],
        default=["ai_hiring"],
        help="Select every AI use case that applies to your company"
    )

    size = st.selectbox(
        "Company size",
        ["large", "small"],
        help="Small business exceptions exist in some states (e.g. Texas)"
    )

    submitted = st.form_submit_button(
        "Analyze My Compliance Risk →",
        use_container_width=True
    )

if submitted:

    if not jurisdictions:
        st.error("Please select at least one jurisdiction.")
        st.stop()

    if not use_cases:
        st.error("Please select at least one AI use case.")
        st.stop()

    profile = {
        "jurisdictions": jurisdictions,
        "role": role,
        "use_cases": use_cases,
        "size": size,
        "company_name": company_name
    }

    with st.spinner("Matching applicable regulations..."):
        matched = match_regulations(profile)

    if not matched:
        st.warning(
            "No regulations matched your profile. "
            "Try adding more jurisdictions or use cases."
        )
        st.stop()

    st.success(
        f"Found **{len(matched)} applicable regulation(s)** "
        f"for your profile."
    )

    # Show matched laws summary
    with st.expander("📋 Matched Regulations (click to expand)"):
        for reg in matched:
            penalty_color = "🔴" if reg["complexity_score"] >= 8 else (
                "🟡" if reg["complexity_score"] >= 5 else "🟢"
            )
            status_badge = (
                "⚠️ PENDING" if reg["status"] == "pending"
                else "⚠️ PARTIAL" if reg["status"] == "partially_revoked"
                else "✅ ENACTED"
            )
            st.markdown(
                f"{penalty_color} **{reg['law_name']}** "
                f"— {reg['jurisdiction']} "
                f"— {status_badge} "
                f"— Complexity: {reg['complexity_score']}/10"
            )

    st.divider()

    # LLM Analysis
    prompt = build_compliance_prompt(profile, matched)

    with st.spinner(
        "Generating compliance analysis with local AI... "
        "This may take 30-60 seconds."
    ):
        try:
            response = ollama.chat(
                model="mistral",
                messages=[{"role": "user", "content": prompt}]
            )
            analysis = response['message']['content']

            st.subheader("📊 Your Compliance Analysis")
            st.markdown(analysis)

            st.download_button(
                label="📄 Download Compliance Report",
                data=analysis.encode('utf-8'),
                file_name=f"compliance_report_{company_name or 'company'}.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(
                f"Error connecting to Ollama: {e}\n\n"
                "Make sure Ollama is running in the background."
            )

    st.divider()
    st.caption(
        "⚠️ AI Compliance Autopilot provides informational guidance only. "
        "This is not legal advice. "
        "Consult a qualified attorney before making compliance decisions."
    )