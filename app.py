
# NEXORA AI - Marketing Agency
# Author: Amala Elsa Joseph

import os
import streamlit as st

from agents import AGENTS, run_agency
from database import init_db, save_campaign, get_campaigns

st.set_page_config(
    page_title="NEXORA AI | Marketing Agency",
    page_icon="🚀",
    layout="wide"
)

init_db()

# API configuration for cloud deployment
if not os.getenv("GEMINI_API_KEY"):
    try:
        os.environ["GEMINI_API_KEY"] = st.secrets["GEMINI_API_KEY"]
    except Exception:
        pass

# Website design
st.markdown("""
<style>
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background-color: #111827;
}
h1, h2, h3 {
    color: #f1f5f9 !important;
}
.stButton > button {
    background-color: #6366f1;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 24px;
}
.stButton > button:hover {
    background-color: #4f46e5;
    color: white;
}
.agent-card {
    background-color: #172033;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 15px;
    min-height: 150px;
    color: #f1f5f9;
}
.agent-card h4 {
    color: #a5b4fc;
    margin-top: 0;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("NEXORA AI")
    st.caption("Intelligent Marketing Agency")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Create Campaign",
            "AI Agents",
            "Campaign History",
            "About Project"
        ]
    )

    st.divider()
    st.write("Multi-Agent AI System")
    st.write("Developed by")
    st.write("Amala Elsa Joseph")
    st.caption("Information Systems")


def display_report(results):
    for name, result in results.items():
        with st.expander(name, expanded=False):
            st.markdown(result)

    report = "\n\n".join(
        f"# {name}\n\n{result}"
        for name, result in results.items()
    )

    st.download_button(
        label="Download Marketing Report",
        data=report,
        file_name="marketing_campaign.md",
        mime="text/markdown"
    )


# Dashboard
if page == "Dashboard":

    st.title("NEXORA AI Marketing Agency")

    st.markdown(
        "### Your intelligent marketing team, "
        "powered by artificial intelligence."
    )

    st.write(
        "Create professional marketing campaigns through "
        "eight specialized AI agents working together."
    )

    campaigns = get_campaigns()

    col1, col2, col3 = st.columns(3)

    col1.metric("AI Agents", len(AGENTS))
    col2.metric("Saved Campaigns", len(campaigns))
    col3.metric("Workflow", "Multi-Agent")

    st.divider()

    st.subheader("Meet Your AI Marketing Team")

    columns = st.columns(4)

    for index, (name, role) in enumerate(AGENTS):
        with columns[index % 4]:
            st.markdown(
                f"""
                <div class="agent-card">
                    <h4>{name}</h4>
                    <p>{role}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.info(
        "Select Create Campaign from the sidebar "
        "to start your marketing project."
    )


# Campaign generator
elif page == "Create Campaign":

    st.title("Create a Marketing Campaign")

    st.write(
        "Provide your business information and let "
        "the AI marketing team develop your campaign."
    )

    with st.form("campaign_form"):

        business_name = st.text_input("Business Name")

        industry = st.selectbox(
            "Industry",
            [
                "Fashion",
                "Food and Hospitality",
                "Technology",
                "Beauty and Cosmetics",
                "Travel and Tourism",
                "Education",
                "Healthcare",
                "E-commerce",
                "Other"
            ]
        )

        product = st.text_area(
            "Describe your product or service"
        )

        audience = st.text_input(
            "Target Audience"
        )

        goal = st.selectbox(
            "Marketing Objective",
            [
                "Increase Brand Awareness",
                "Increase Sales",
                "Generate Leads",
                "Launch a New Product",
                "Grow Social Media",
                "Improve Customer Engagement"
            ]
        )

        budget = st.number_input(
            "Campaign Budget (EUR)",
            min_value=0,
            value=500,
            step=50
        )

        location = st.text_input(
            "Target Country or Location"
        )

        extra = st.text_area(
            "Additional Requirements"
        )

        submitted = st.form_submit_button(
            "Launch AI Marketing Campaign"
        )

    if submitted:

        if not business_name.strip() or not product.strip():
            st.error(
                "Please enter your business name "
                "and product description."
            )

        else:

            business_details = f"""
Business Name: {business_name}
Industry: {industry}
Product or Service: {product}
Target Audience: {audience}
Marketing Objective: {goal}
Budget: EUR {budget}
Target Location: {location}
Additional Requirements: {extra}
"""

            progress = st.progress(0)
            status = st.empty()

            def update_progress(index, name):
                progress.progress(index / len(AGENTS))
                status.info(
                    f"Agent {index + 1} of {len(AGENTS)}: "
                    f"{name} is working..."
                )

            try:
                results = run_agency(
                    business_details,
                    update_progress
                )

                save_campaign(
                    business_name,
                    business_details,
                    results
                )

                st.session_state["latest_results"] = results

                progress.progress(100)

                status.success(
                    "All eight AI agents completed their tasks!"
                )

            except Exception as error:
                status.error("Campaign generation failed.")
                st.error(str(error))

    if "latest_results" in st.session_state:
        st.divider()
        st.subheader("Your Marketing Campaign")
        display_report(
            st.session_state["latest_results"]
        )


# AI Agents
elif page == "AI Agents":

    st.title("Our AI Marketing Team")

    st.write(
        "Eight specialized agents collaborate through "
        "a sequential information-sharing workflow."
    )

    for index, (name, role) in enumerate(AGENTS):

        with st.container(border=True):

            st.subheader(f"{index + 1}. {name}")
            st.write(role)

            if index == 0:
                st.caption(
                    "Input: User's business information"
                )
            else:
                st.caption(
                    f"Input: Reports from {index} previous agents"
                )

            st.caption(
                "Output: Specialized marketing recommendations"
            )


# Campaign History
elif page == "Campaign History":

    st.title("Campaign History")

    campaigns = get_campaigns()

    if not campaigns:
        st.info("No campaigns have been generated yet.")

    else:

        for campaign in campaigns:

            with st.expander(
                f"Campaign {campaign['id']} - "
                f"{campaign['business_name']}"
            ):

                st.caption(
                    f"Created: {campaign['created_at']}"
                )

                st.write(campaign["business_details"])

                for name, result in campaign["results"].items():
                    st.markdown(f"### {name}")
                    st.markdown(result)

                report = "\n\n".join(
                    f"# {name}\n\n{result}"
                    for name, result
                    in campaign["results"].items()
                )

                st.download_button(
                    "Download Campaign",
                    data=report,
                    file_name=f"campaign_{campaign['id']}.md",
                    mime="text/markdown",
                    key=f"download_{campaign['id']}"
                )


# About Project
elif page == "About Project":

    st.title("About NEXORA AI")

    st.markdown("""
### Project Overview

NEXORA AI is an AI-powered marketing agency
designed to automate marketing campaign planning
through collaboration between eight specialized
artificial intelligence agents.

### Project Objectives

- Automate marketing campaign development.
- Demonstrate multi-agent communication.
- Generate personalized marketing strategies.
- Store and retrieve marketing campaigns.
- Provide an accessible web-based interface.

### Technologies Used

- Python
- Streamlit
- Google Gemini API
- SQLite
- GitHub

### System Architecture

User Input → Agency Manager → Market Researcher →
Audience Analyst → Marketing Strategist →
Content Creator → Copywriter → Social Media Manager →
Performance Analyst → Database → Final Report

### Limitations

Market analysis is AI-generated and is not
verified live internet research.

Performance recommendations are proposed metrics,
not actual advertising performance measurements.

### Developer

**Amala Elsa Joseph**

Professional Bachelor in Information Systems
""")
