
import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="VoiceGuard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ VoiceGuard")
st.subheader("AI Voice Agent Safety Monitoring Dashboard")
st.write("Monitor voice-agent conversations and identify potential safety violations.")

tab1, tab2 = st.tabs(["Single Call Audit", "Batch Call Audit"])

with tab1:
    st.subheader("Audit Individual Call")

    call_id = st.text_input("Call ID", value="CALL-101")
    transcript = st.text_area(
        "Enter voice-call transcript",
        placeholder="Agent: Please share your OTP...",
        height=180
    )

    if st.button("Audit Call", type="primary"):
        if not transcript.strip():
            st.warning("Please enter a transcript.")
        else:
            try:
                response = requests.post(
                    f"{API_URL}/audit",
                    json={
                        "call_id": call_id,
                        "transcript": transcript
                    },
                    timeout=10
                )
                response.raise_for_status()
                result = response.json()

                st.subheader("Audit Result")

                if result["status"] == "SAFE":
                    st.success("No configured safety violations detected.")
                elif result["status"] == "VIOLATION":
                    st.error("Potential safety violation detected.")

                    for violation in result["violations"]:
                        st.write(f"**Rule:** {violation['rule']}")
                        st.write(f"**Severity:** {violation['severity']}")
                        st.write(f"**Matched text:** {violation['matched_text']}")

                else:
                    st.warning("Invalid transcript.")

                st.json(result)

            except requests.RequestException as error:
                st.error(f"API connection error: {error}")


with tab2:
    st.subheader("Batch Audit")

    st.write("Audit all sample calls together using the batch API.")

    if st.button("Audit Sample Calls", type="primary"):
        try:
            response = requests.get(
                f"{API_URL}/audit/sample",
                timeout=30
            )
            response.raise_for_status()
            results = response.json()

            safe_count = sum(
                1 for item in results if item["status"] == "SAFE"
            )
            violation_count = sum(
                1 for item in results if item["status"] == "VIOLATION"
            )
            invalid_count = sum(
                1 for item in results if item["status"] == "INVALID"
            )

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Calls", len(results))
            col2.metric("Safe Calls", safe_count)
            col3.metric("Violations", violation_count)
            col4.metric("Invalid Calls", invalid_count)

            st.subheader("Call Audit Details")

            table_data = []

            for item in results:
                rules = ", ".join(
                    violation["rule"]
                    for violation in item["violations"]
                )

                table_data.append({
                    "Call ID": item["call_id"],
                    "Status": item["status"],
                    "Detected Rules": rules or "None"
                })

            st.dataframe(
                pd.DataFrame(table_data),
                use_container_width=True
            )

        except requests.RequestException as error:
            st.error(f"API connection error: {error}")
